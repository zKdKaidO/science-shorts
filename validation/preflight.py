"""Production preflight: kiểm môi trường, cấu trúc project, tài nguyên hình/âm TRƯỚC khi render.

Không render video, không sinh voice, không ghi file vào project (trừ file tạm thử quyền ghi, xoá ngay).
Tài nguyên hình được xác định bằng cách CHẠY hàm cảnh ở nhiều mốc (như preflight.py) trong lúc ghi lại
mọi lần mở ảnh / quét thư mục clip — chỉ thay hàm tạm thời trong tiến trình kiểm tra, không sửa engine.

Hợp đồng (xem docs/api/preflight.md):
  mức: PASS | WARNING | ERROR; trạng thái tổng = ERROR nếu có ERROR, WARNING nếu có WARNING, còn lại PASS.
  exit: 0 không có ERROR · 1 có ERROR · 2 sai cú pháp lệnh · 3 lỗi nội bộ của preflight.
"""
import argparse
import contextlib
import importlib.util
from core.projects import temporary_video as nap_tam, project_scripts
from tools.shorts_v3.address import address_errors
import io
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DU_AN = ROOT / "projects"
THANH_PHAM = ROOT / "outputs"
SCHEMA = "science-shorts.preflight/1"
PASS, WARNING, ERROR = "PASS", "WARNING", "ERROR"
MODES = ("production", "preview")
NHOM_TEN = {"moi_truong": "Môi trường", "du_an": "Dự án", "hinh": "Tài nguyên hình",
            "am": "Tài nguyên âm thanh", "canh": "Chạy thử cảnh"}
THU_VIEN_BAT_BUOC = ("numpy", "PIL", "moderngl", "glfw", "glcontext")
MAX_ENGINE_LINES = 40


def rel(p):
    if p is None:
        return None
    p = Path(p)
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except (ValueError, OSError):
        return str(p)


class KetQua:
    def __init__(self, du_an, mode):
        self.du_an, self.mode, self.muc, self.engine_output = du_an, mode, [], []

    def them(self, status, code, nhom, message, hint=None, scene=None, path=None, details=None):
        self.muc.append(dict(status=status, code=code, category=nhom, message=message, hint=hint,
                             scene=scene, path=rel(path), details=details))

    def co(self, code):
        return any(m["code"] == code for m in self.muc)

    @property
    def status(self):
        s = {m["status"] for m in self.muc}
        return ERROR if ERROR in s else WARNING if WARNING in s else PASS

    def json(self):
        dem = {k: sum(m["status"] == k for m in self.muc) for k in (PASS, WARNING, ERROR)}
        return dict(schema=SCHEMA, status=self.status, project=self.du_an, mode=self.mode,
                    scope=getattr(self, "pham_vi", None),
                    summary=dict(passed=dem[PASS], warnings=dem[WARNING], errors=dem[ERROR]),
                    checks=self.muc, engine_output=self.engine_output[-MAX_ENGINE_LINES:])


# =====================================================================  môi trường (có thể thay khi test)
class MoiTruong:
    """Các phép thử môi trường thật. Test thay bằng lớp giả để mô phỏng GPU/NVENC hỏng."""

    def python(self):
        return sys.version.split()[0], sys.version_info[:2]

    def co_thu_vien(self, ten):
        return importlib.util.find_spec(ten) is not None

    def which(self, ten):
        return shutil.which(ten)

    def nvenc(self):
        """(có trong danh sách encoder, thông báo lỗi khi mã hoá thử hoặc None)."""
        p = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if "h264_nvenc" not in p.stdout:
            return False, None
        t = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-f", "lavfi", "-i",
                            "color=c=black:s=256x256:d=0.1", "-c:v", "h264_nvenc", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        return True, (None if t.returncode == 0 else (t.stderr.strip().splitlines() or ["rc %d" % t.returncode])[-1])

    def gpu(self):
        """Tên thiết bị OpenGL (mở rồi đóng Renderer, không vẽ frame nào); lỗi -> exception."""
        from core.gpu_renderer import Renderer
        with Renderer(motion_samples=0) as r:
            return r.device


def kiem_moi_truong(kq, env, mode, out_dirs, target_mp4):
    N = "moi_truong"
    ver, vi = env.python()
    if vi == (3, 9):
        kq.them(PASS, "ENV_PYTHON_OK", N, "Python {}".format(ver))
    else:
        kq.them(WARNING, "ENV_PYTHON_VERSION", N, "Đang dùng Python {}, môi trường render chuẩn là 3.9.x".format(ver),
                "Chạy bằng Python 3.9.13 (C:\\Users\\...\\Python39\\python.exe)")
    thieu = [t for t in THU_VIEN_BAT_BUOC if not env.co_thu_vien(t)]
    if thieu:
        kq.them(ERROR, "ENV_LIB_MISSING", N, "Thiếu thư viện bắt buộc: {}".format(", ".join(thieu)),
                "Cài vào Python 3.9 render theo requirements.txt", details=dict(missing=thieu))
    else:
        kq.them(PASS, "ENV_LIBS_OK", N, "Đủ thư viện: " + ", ".join(THU_VIEN_BAT_BUOC))
    ff = {}
    for tool in ("ffmpeg", "ffprobe"):
        ff[tool] = env.which(tool)
        if ff[tool]:
            kq.them(PASS, "ENV_{}_OK".format(tool.upper()), N, "Có {}".format(tool))
        else:
            kq.them(ERROR, "ENV_{}_MISSING".format(tool.upper()), N, "Không tìm thấy {} trong PATH".format(tool),
                    "Cài FFmpeg bản gyan.dev full (có NVENC) và thêm vào PATH")
    if mode == "production":
        if not ff["ffmpeg"]:
            kq.them(ERROR, "ENV_NVENC_UNKNOWN", N, "Không kiểm được NVENC vì thiếu ffmpeg", "Cài ffmpeg trước")
        else:
            listed, err = env.nvenc()
            if not listed:
                kq.them(ERROR, "ENV_NVENC_MISSING", N, "FFmpeg không có encoder h264_nvenc (bắt buộc khi dựng MP4)",
                        "Dùng bản FFmpeg hỗ trợ NVIDIA NVENC")
            elif err:
                kq.them(ERROR, "ENV_NVENC_FAILED", N, "h264_nvenc có trong FFmpeg nhưng mã hoá thử thất bại: " + err,
                        "Kiểm tra driver NVIDIA / phiên NVENC đang bận (OBS, trình ghi màn hình)")
            else:
                kq.them(PASS, "ENV_NVENC_OK", N, "h264_nvenc mã hoá thử thành công")
    else:
        kq.them(PASS, "ENV_NVENC_NOT_REQUIRED", N, "Chế độ preview chỉ xuất PNG, không cần NVENC")
    if thieu and ({"moderngl", "glfw", "glcontext"} & set(thieu)):
        kq.them(ERROR, "ENV_GPU_UNAVAILABLE", N, "Không thử được GPU vì thiếu moderngl/glfw/glcontext",
                "Cài đủ thư viện; project này chỉ render bằng GPU NVIDIA")
    else:
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                device = env.gpu()
            kq.engine_output += buf.getvalue().splitlines()
            if "nvidia" in str(device).lower():
                kq.them(PASS, "ENV_GPU_OK", N, "GPU OpenGL: {}".format(device))
            else:
                kq.them(ERROR, "ENV_GPU_NOT_NVIDIA", N, "Renderer OpenGL không phải NVIDIA: {}".format(device),
                        "Render chỉ chạy trên GPU NVIDIA; chọn GPU NVIDIA cho python.exe trong NVIDIA Control Panel")
        except Exception as exc:     # mọi lỗi khởi tạo GPU đều là ERROR có ghi lý do, không nuốt thành PASS
            kq.them(ERROR, "ENV_GPU_UNAVAILABLE", N, "Không khởi tạo được GPU/OpenGL: {}: {}".format(
                type(exc).__name__, exc), "Kiểm tra driver NVIDIA, màn hình gắn GPU, phiên Remote Desktop")
    for d in out_dirs:
        thu = Path(d)
        while not thu.exists() and thu.parent != thu:      # pipeline tự mkdir(parents=True): thử thư mục tổ tiên có thật
            thu = thu.parent
        try:
            with tempfile.TemporaryFile(dir=thu):
                pass
            kq.them(PASS, "ENV_OUTPUT_WRITABLE", N, "Ghi được vào {}".format(rel(thu)), path=thu)
        except OSError as exc:
            kq.them(ERROR, "ENV_OUTPUT_NOT_WRITABLE", N, "Không ghi được vào {}: {}".format(rel(thu), exc),
                    "Kiểm tra quyền thư mục / ổ đĩa", path=thu)
        try:
            free = shutil.disk_usage(thu).free
            if free < 200 * 2**20:
                kq.them(ERROR, "ENV_DISK_FULL", N, "Ổ đĩa chỉ còn {:.0f} MB".format(free / 2**20), "Giải phóng dung lượng", path=thu)
            elif free < 2 * 2**30:
                kq.them(WARNING, "ENV_DISK_LOW", N, "Ổ đĩa còn {:.1f} GB (video dài cần vài GB tạm)".format(free / 2**30),
                        "Giải phóng dung lượng trước khi dựng bản dài", path=thu)
        except OSError:
            pass
    if mode == "production" and target_mp4 is not None and target_mp4.exists():
        try:
            with open(target_mp4, "r+b"):
                pass
            kq.them(PASS, "ENV_OUTPUT_FILE_FREE", N, "{} có sẵn và không bị khoá (sẽ bị ghi đè)".format(rel(target_mp4)),
                    path=target_mp4)
        except PermissionError:
            kq.them(ERROR, "ENV_OUTPUT_LOCKED", N, "{} đang bị chương trình khác mở".format(rel(target_mp4)),
                    "Đóng MP4 trong Camtasia/trình phát rồi chạy lại", path=target_mp4)


# =====================================================================  dự án
def tim_du_an(ten):
    p = Path(ten)
    if p.is_dir() and (p / "video.py").exists():
        return p.resolve()
    return DU_AN / ten


def vi_tri_loi(exc, directory):
    """Dòng cuối của traceback nằm trong thư mục project (file:dòng) để chỉ ra chỗ hỏng."""
    frames = [(fr.filename, fr.lineno) for fr in traceback.extract_tb(exc.__traceback__)]
    if isinstance(exc, SyntaxError) and exc.filename:
        frames.append((exc.filename, exc.lineno))
    for name, line in reversed(frames):
        try:
            Path(name).resolve().relative_to(directory)
            return "{}:{}".format(Path(name).name, line)
        except (ValueError, OSError):        # frame ảo như '<frozen importlib._bootstrap>'
            continue
    return None


def kiem_khung(kq, module):
    N = "du_an"
    ok = True
    for attr in ("TEN", "KHUNG"):
        if not hasattr(module, attr):
            kq.them(ERROR, "PROJECT_FIELD_MISSING", N, "video.py thiếu {}".format(attr), "Xem hợp đồng video.py trong CLAUDE.md mục 3")
            ok = False
    if not ok:
        return []
    from core import CORE_VERSION
    mn = getattr(module, "CORE_MIN", (1, 0, 0))
    if tuple(mn) > tuple(CORE_VERSION):
        kq.them(ERROR, "PROJECT_CORE_TOO_OLD", N, "Video cần core ≥ {}, core hiện tại {}".format(
            ".".join(map(str, mn)), ".".join(map(str, CORE_VERSION))), "Cập nhật core")
    rows, seen = [], set()
    if not isinstance(module.KHUNG, (list, tuple)) or not module.KHUNG:
        kq.them(ERROR, "PROJECT_KHUNG_INVALID", N, "KHUNG phải là danh sách không rỗng")
        return []
    for i, row in enumerate(module.KHUNG):
        lab = "KHUNG[{}]".format(i)
        if not isinstance(row, (list, tuple)) or len(row) != 6:
            kq.them(ERROR, "PROJECT_KHUNG_INVALID", N, "{} phải có 6 phần tử (số, tên, hàm, thời lượng, vào, ra)".format(lab))
            continue
        k, name, fn, dur, fin, fout = row
        loi = []
        if not isinstance(k, int) or isinstance(k, bool) or k < 1:
            loi.append("số khung phải là số nguyên ≥ 1")
        elif k in seen:
            loi.append("số khung {} bị trùng".format(k))
        if not callable(fn):
            loi.append("hàm cảnh không gọi được")
        if not isinstance(dur, (int, float)) or isinstance(dur, bool) or not math.isfinite(dur) or dur <= 0:
            loi.append("thời lượng gốc phải là số > 0")
        if not (fin is True or fin is False or (isinstance(fin, (int, float)) and fin >= 0)):
            loi.append("'vào' phải là True/False/số giây ≥ 0")
        if loi:
            kq.them(ERROR, "PROJECT_KHUNG_INVALID", N, "{}: {}".format(lab, "; ".join(loi)), scene=k if isinstance(k, int) else None)
            continue
        seen.add(k)
        rows.append(dict(k=k, name=name, fn=fn, reference=float(dur)))
    if rows and not kq.co("PROJECT_KHUNG_INVALID"):
        kq.them(PASS, "PROJECT_KHUNG_OK", N, "{} khung hợp lệ".format(len(rows)))
    return rows


def kiem_file_du_an(kq, directory, mode, ban_giao=None):
    N = "du_an"
    ban_giao = (mode == "production") if ban_giao is None else ban_giao
    p = directory / "title.txt"
    if p.is_file() and p.stat().st_size > 0:
        kq.them(PASS, "PROJECT_TIEU_DE_OK", N, "Có title.txt", path=p)
    else:
        kq.them(ERROR if mode == "production" and ban_giao else WARNING, "PROJECT_TIEU_DE_MISSING", N,
                "Thiếu hoặc rỗng title.txt (bắt buộc khi bàn giao: tiêu đề, mô tả, nguồn)",
                "Viết title.txt kèm danh sách nguồn", path=p)
    p = directory / "script.txt"
    if p.is_file() and p.stat().st_size > 0:
        kq.them(PASS, "PROJECT_KICH_BAN_OK", N, "Có script.txt", path=p)
    else:
        kq.them(WARNING, "PROJECT_KICH_BAN_MISSING", N, "Thiếu script.txt (không cần để render, cần để sinh voice và soát nguồn)",
                "Giữ kịch bản đã duyệt trong script.txt", path=p)


# =====================================================================  âm thanh
def kiem_voice(kq, rows, directory, mode, co_ffprobe, pham_vi=None):
    """-> {k: thời lượng giây} của voice đọc được. pham_vi = các khung được dựng lần này (None = mọi khung).
    Thiếu voice ngoài phạm vi chỉ là WARNING; voice rỗng/hỏng ở BẤT KỲ khung nào vẫn ERROR vì pipeline.plan()
    và prepare_audio() đọc voice của mọi khung."""
    from core import pipeline
    N = "am"
    vd = directory / "voice"
    durs = {}
    trong = (lambda k: True) if pham_vi is None else (lambda k: k in pham_vi)
    thieu_muc = ERROR if mode == "production" else WARNING
    if not vd.is_dir():
        if pham_vi is not None and not any(trong(r["k"]) for r in rows):
            thieu_muc = WARNING
        kq.them(thieu_muc, "VOICE_DIR_MISSING", N, "Không có thư mục voice/ — mọi khung sẽ dùng thời lượng mặc định, không có lời đọc",
                "Sinh voice: python tools/sinh_voice.py {}".format(directory.name.replace("video_", "", 1)), path=vd)
        return durs
    for r in rows:
        k = r["k"]
        cac = [vd / "khung_{:02d}.{}".format(k, e) for e in pipeline.EXTENSIONS]
        co = [p for p in cac if p.is_file()]
        if not co:
            kq.them(thieu_muc if trong(k) else WARNING, "VOICE_MISSING", N,
                    "Khung {} ({}) không có voice — engine sẽ im lặng dùng thời lượng gốc {:.2f}s{}".format(
                k, r["name"], r["reference"], "" if trong(k) else " (ngoài phạm vi lần dựng này)"), "Sinh voice cho khung này: python tools/sinh_voice.py {} --khung {}".format(
                directory.name.replace("video_", "", 1), k), scene=k, path=vd / "khung_{:02d}.wav".format(k))
            continue
        chon = co[0]                                  # cùng thứ tự ưu tiên với pipeline.voice_file
        if len(co) > 1:
            kq.them(WARNING, "VOICE_DUPLICATE", N, "Khung {} có {} file voice; engine dùng {}".format(k, len(co), chon.name),
                    "Xoá/đổi tên bản không dùng để tránh nhầm", scene=k, path=chon, details=dict(files=[p.name for p in co]))
        if chon.stat().st_size == 0:
            kq.them(ERROR, "VOICE_EMPTY", N, "File voice khung {} rỗng (0 byte)".format(k), "Sinh lại voice khung này", scene=k, path=chon)
            continue
        if not co_ffprobe:
            kq.them(WARNING, "VOICE_NOT_PROBED", N, "Không đọc thử được voice khung {} vì thiếu ffprobe".format(k), scene=k, path=chon)
            continue
        try:
            info = pipeline.probe(chon)
            st = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
            if st is None:
                raise ValueError("không có luồng audio")
            d = float(st.get("duration") or info["format"]["duration"])
            if not math.isfinite(d) or d <= 0:
                raise ValueError("thời lượng {}".format(d))
        except (subprocess.CalledProcessError, ValueError, KeyError, json.JSONDecodeError) as exc:
            kq.them(ERROR, "VOICE_UNREADABLE", N, "Không đọc được voice khung {}: {}".format(k, str(exc).strip()[:200]),
                    "Kiểm tra file, sinh lại voice khung này", scene=k, path=chon)
            continue
        durs[k] = d
        kq.them(PASS, "VOICE_OK", N, "Khung {}: {} {:.2f}s".format(k, chon.name, d), scene=k, path=chon,
                details=dict(duration_s=round(d, 3), codec=st.get("codec_name"), sample_rate=st.get("sample_rate"),
                             channels=st.get("channels")))
    known = {r["k"] for r in rows}
    for p in sorted(vd.glob("khung_*.*")):
        m = re.fullmatch(r"khung_(\d+)\.(\w+)", p.name)
        if m and m.group(2) in pipeline.EXTENSIONS and int(m.group(1)) not in known:
            kq.them(WARNING, "VOICE_ORPHAN", N, "{} không ứng với khung nào trong KHUNG".format(p.name), path=p)
    return durs


def kiem_moc(kq, directory, rows, durs, mode):
    N = "am"
    src = (directory / "video.py").read_text(encoding="utf-8", errors="replace")
    if "cues_tu_moc" not in src:
        return
    p = directory / "voice" / "moc_chu.json"
    if not p.is_file():
        kq.them(ERROR if mode == "production" else WARNING, "CUES_MOC_MISSING", N,
                "video.py dùng cues_tu_moc nhưng thiếu voice/moc_chu.json — phụ đề sẽ im lặng lệch khỏi lời đọc",
                "Chạy: python tools/moc_phu_de.py {}".format(directory.name.replace("video_", "", 1)), path=p)
        return
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        kq.them(ERROR, "CUES_MOC_INVALID", N, "moc_chu.json hỏng: {}".format(exc), "Chạy lại tools/moc_phu_de.py", path=p)
        return
    thieu = [r["k"] for r in rows if r["k"] in durs and not data.get("%02d" % r["k"])]
    for k in thieu:
        kq.them(WARNING, "CUES_MOC_KHUNG_MISSING", N, "moc_chu.json không có mốc chữ cho khung {}".format(k),
                "Chạy lại tools/moc_phu_de.py", scene=k, path=p)
    m_moc = p.stat().st_mtime
    cu = []
    from core import pipeline
    for r in rows:
        v = pipeline.voice_file(r["k"], directory / "voice")
        if v is not None and v.stat().st_mtime > m_moc + 1:
            cu.append(r["k"])
    if cu:
        kq.them(WARNING, "CUES_MOC_STALE", N, "Voice khung {} mới hơn moc_chu.json — mốc phụ đề có thể đã cũ".format(
            ", ".join(map(str, cu))), "Chạy lại tools/moc_phu_de.py", path=p, details=dict(scenes=cu))
    if (p.parent / "loi_doc.json").is_file() or (p.parent / "moc_loi.json").is_file():
        from tools import loi_doc
        try:
            verified = loi_doc.moc(p.parent)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            kq.them(ERROR, "CUES_V2_INVALID", N, str(exc), "Kiểm WAV và căn lại lời", path=p)
            return
        if verified is not None:
            missing = [r["k"] for r in rows if r["k"] in durs and f"{r['k']:02d}" not in verified]
            if missing:
                kq.them(WARNING, "CUES_V2_LOW", N, f"Khung {missing} thiếu mốc v2 tin cậy",
                        "Dùng mốc hình và so phụ đề với giọng thực", path=p)
                return
    if not thieu and not cu:
        kq.them(PASS, "CUES_MOC_OK", N, "moc_chu.json có mốc cho mọi khung có voice", path=p)


def kiem_sfx_nhac(kq, module, rows, durs, directory):
    N = "am"
    from audio import am_thanh, thu_vien_am
    cfg_v2 = getattr(module, "AM_THANH", None)
    v2 = isinstance(cfg_v2, dict) and cfg_v2.get("phien_ban") == 2
    if v2:
        try:
            from audio.design.tai_nguyen import kiem
            notes = kiem(cfg_v2, rows, durs, directory)
            for note in notes:
                kq.them(WARNING, "AUDIO_V2_WARNING", N, note)
            if not notes:
                kq.them(PASS, "AUDIO_V2_OK", N, "Tài nguyên AM_THANH v2 hợp lệ")
        except (ValueError, TypeError, KeyError, IndexError, AttributeError, OSError, ImportError) as exc:
            kq.them(ERROR, "AUDIO_V2_INVALID", N, str(exc), "Kiểm tra AM_THANH và thư viện")
            return
        if not (cfg_v2.get("sfx") or {}).get("giu_sfx_cu"):
            return
    sfx = getattr(module, "SFX", {}) or {}
    known = {r["k"] for r in rows}
    if not isinstance(sfx, dict):
        kq.them(ERROR, "SFX_INVALID", N, "SFX phải là dict {khung: [(t, tên, ...)]}")
        sfx = {}
    loi = 0
    da_bao = set()
    for k, evs in sfx.items():
        if k not in known:
            kq.them(WARNING, "SFX_SCENE_UNKNOWN", N, "SFX có khung {} không nằm trong KHUNG (bị bỏ qua)".format(k), scene=k)
        try:
            evs = am_thanh.expand(evs)
        except Exception as exc:
            kq.them(ERROR, "SFX_INVALID", N, "Sự kiện SFX khung {} sai dạng: {}".format(k, exc), scene=k)
            loi += 1
            continue
        for ev in evs:
            if not isinstance(ev, (list, tuple)) or len(ev) < 2 or not isinstance(ev[1], str):
                kq.them(ERROR, "SFX_INVALID", N, "Sự kiện SFX khung {} sai dạng: {!r}".format(k, ev), scene=k)
                loi += 1
                continue
            name = ev[1]
            if (k, name) in da_bao:
                continue
            if thu_vien_am.la_ten_lib(name):
                try:
                    if name.startswith("lib?:"):
                        nhom = thu_vien_am.nhom_moi(name[5:].strip("/"))
                        ds = [m for m in thu_vien_am.muc_luc().get("sfx", {}).values() if m["nhom"] == nhom]
                        if not ds:
                            raise ValueError("nhóm '{}' chưa có âm".format(nhom))
                    else:
                        ds = [thu_vien_am.tim_sfx(name)]
                    hong = [m["file"] for m in ds if not (thu_vien_am.GOC / m["file"]).is_file()
                            or (thu_vien_am.GOC / m["file"]).stat().st_size == 0]
                    if hong:
                        da_bao.add((k, name))
                        loi += 1
                        kq.them(ERROR, "SFX_LIB_FILE_MISSING", N, "Âm thư viện {} (khung {}) có trong mục lục nhưng thiếu/rỗng file WAV: {}".format(
                            name, k, ", ".join(hong[:3])), "Nhập lại thư viện âm (WAV không có trên git)", scene=k,
                            path=thu_vien_am.GOC / hong[0])
                except ValueError as exc:
                    da_bao.add((k, name))
                    loi += 1
                    kq.them(ERROR, "SFX_LIB_MISSING", N, "Khung {}: {}".format(k, exc), "Xem audio/library/muc_luc.json", scene=k)
            elif name not in am_thanh.GEN and not any((am_thanh.SFX_DIR / "{}.{}".format(name, e)).exists()
                                                      for e in ("wav", "mp3", "ogg", "flac", "m4a", "aac")):
                da_bao.add((k, name))
                loi += 1
                kq.them(ERROR, "SFX_UNKNOWN", N, "Khung {}: không có âm '{}' (render sẽ dừng khi trộn âm)".format(k, name),
                        "Xem tên âm trong docs/api/audio.md", scene=k)
    if sfx and not loi:
        kq.them(PASS, "SFX_OK", N, "Mọi tên âm trong SFX đều tồn tại ({} khung)".format(len(sfx)))
    nhac = None if v2 else getattr(module, "NHAC", None)
    if nhac:
        cfg = dict(thu_vien_am.NHAC_MAC_DINH, **nhac)
        do_dai = sum(durs.get(r["k"], r["reference"]) for r in rows)
        try:
            m = thu_vien_am.chon_nhac(cfg, do_dai, directory.name)
            f = thu_vien_am.GOC / m["file"]
            if not f.is_file() or f.stat().st_size == 0:
                kq.them(ERROR, "MUSIC_FILE_MISSING", N, "Bài nhạc {} có trong mục lục nhưng thiếu/rỗng file".format(m["file"]),
                        "Nhập lại thư viện nhạc", path=f)
            else:
                kq.them(PASS, "MUSIC_OK", N, "Nhạc nền: {}".format(m["file"]), path=f)
                if thu_vien_am.chi_youtube([m["id"]]):
                    kq.them(WARNING, "MUSIC_YOUTUBE_ONLY", N, "Bài {} chỉ được dùng trên YouTube".format(m["file"]),
                            "Không đăng bản này lên TikTok/Reels")
        except (ValueError, KeyError) as exc:
            kq.them(ERROR, "MUSIC_MISSING", N, "NHAC đã khai báo nhưng không chọn được bài: {}".format(exc),
                    "Nhập nhạc vào thư viện hoặc bỏ NHAC trong video.py")


# =====================================================================  chạy thử cảnh + ghi lại tài nguyên hình
class GhiTaiNguyen:
    """Thay tạm PIL.Image.open, pathlib.Path.glob, the_chu.find_asset để ghi lại tài nguyên cảnh thực sự dùng."""

    def __init__(self):
        self.mo, self.clip, self.photo_none = {}, {}, {}
        self.k = None

    def __enter__(self):
        import pathlib
        from PIL import Image
        from core import the_chu
        self._goc = (Image.open, pathlib.Path.glob, the_chu.find_asset)
        open_goc, glob_goc, find_goc = self._goc
        ghi = self

        def mo(fp, *a, **kw):
            path = Path(fp) if isinstance(fp, (str, Path)) else None
            try:
                im = open_goc(fp, *a, **kw)
            except Exception as exc:
                if path is not None:
                    ghi.mo.setdefault(path, [type(exc).__name__ + ": " + str(exc), set()])[1].add(ghi.k)
                raise
            if path is not None:
                ghi.mo.setdefault(path, [None, set()])[1].add(ghi.k)
            return im

        def glob(self_, pattern):
            res = list(glob_goc(self_, pattern))
            if self_.name.startswith("clip_"):
                e = ghi.clip.setdefault(self_, [self_.is_dir(), len(res), set()])
                e[2].add(ghi.k)
            return iter(res)

        def find_asset(name):
            p = find_goc(name)
            if p is None:
                ghi.photo_none.setdefault(name, set()).add(ghi.k)
            return p

        Image.open, pathlib.Path.glob, the_chu.find_asset = mo, glob, find_asset
        return self

    def __exit__(self, *exc):
        import pathlib
        from PIL import Image
        from core import the_chu
        Image.open, pathlib.Path.glob, the_chu.find_asset = self._goc
        return False


def chay_canh(kq, rows, mau, directory):
    import numpy as np
    from core.engine import Layer
    N = "canh"
    loi_canh = {}
    buf = io.StringIO()
    with GhiTaiNguyen() as g, contextlib.redirect_stdout(buf):
        for r in rows:
            g.k = r["k"]
            for u in np.linspace(0, r["reference"], mau):
                img, add = Layer(), Layer()
                try:
                    r["fn"](img, add, float(u), r["reference"])
                    for layer in (img, add):
                        for _src, records in layer.groups:
                            a = np.asarray(records)
                            if a.size and not np.isfinite(a).all():
                                raise FloatingPointError("bản ghi vẽ có NaN/Inf")
                        for job in layer.mesh_jobs:
                            if not np.isfinite(job.mesh.vertices).all():
                                raise FloatingPointError("mesh có NaN/Inf")
                except Exception as exc:
                    key = (r["k"], type(exc).__name__, str(exc)[:160])
                    if key not in loi_canh:
                        loi_canh[key] = (float(u), exc, vi_tri_loi(exc, directory))
    kq.engine_output += buf.getvalue().splitlines()
    return g, loi_canh


def bao_hinh(kq, g, loi_canh, rows, directory, quet_tinh=True):
    N, NC = "hinh", "canh"
    assets = directory / "assets"
    path_loi = set()
    for path, (err, ks) in sorted(g.mo.items(), key=lambda x: str(x[0])):
        sc = sorted(k for k in ks if k is not None)
        if err is None:
            continue
        path_loi.add(str(path))
        if not path.exists():
            code, msg, hint = "ASSET_MISSING", "Thiếu file ảnh {}".format(rel(path)), "Đặt lại file (xem assets/CREDIT.txt, chuan_bi_canh_that.py)"
        elif path.stat().st_size == 0:
            code, msg, hint = "ASSET_EMPTY", "File ảnh rỗng (0 byte): {}".format(rel(path)), "Tải/xuất lại file"
        else:
            code, msg, hint = "ASSET_UNREADABLE", "Không đọc được ảnh {}: {}".format(rel(path), err[:160]), "Xuất lại file đúng định dạng"
        kq.them(ERROR, code, N, msg + " (khung {})".format(", ".join(map(str, sc))), hint,
                scene=sc[0] if len(sc) == 1 else None, path=path, details=dict(scenes=sc))
    for d, (is_dir, n, ks) in sorted(g.clip.items(), key=lambda x: str(x[0])):
        sc = sorted(k for k in ks if k is not None)
        if not is_dir:
            kq.them(ERROR, "ASSET_CLIP_MISSING", N, "Thiếu thư mục cảnh thật {} — engine sẽ im lặng bỏ trống cảnh (khung {})".format(
                rel(d), ", ".join(map(str, sc))), "Chạy chuan_bi_canh_that.py của project hoặc chép lại thư mục clip",
                scene=sc[0] if len(sc) == 1 else None, path=d, details=dict(scenes=sc))
        elif n == 0:
            kq.them(ERROR, "ASSET_CLIP_EMPTY", N, "Thư mục cảnh thật {} không có hình *.jpg (khung {})".format(
                rel(d), ", ".join(map(str, sc))), "Chạy lại chuan_bi_canh_that.py", path=d, details=dict(scenes=sc))
        else:
            rong = [p.name for p in d.iterdir() if p.is_file() and p.stat().st_size == 0]
            if rong:
                kq.them(ERROR, "ASSET_EMPTY", N, "{} có {} hình rỗng (vd {})".format(rel(d), len(rong), rong[0]),
                        "Chạy lại chuan_bi_canh_that.py", path=d, details=dict(files=rong[:10]))
            else:
                kq.them(PASS, "ASSET_CLIP_OK", N, "{}: {} hình (khung {})".format(rel(d), n, ", ".join(map(str, sc))),
                        path=d, details=dict(frames=n, scenes=sc))
    ok_imgs = [p for p, (err, _) in g.mo.items() if err is None]
    if ok_imgs:
        kq.them(PASS, "ASSET_IMAGES_OK", N, "{} file ảnh được cảnh mở thành công".format(len(ok_imgs)))
    for name, ks in sorted(g.photo_none.items()):
        sc = sorted(k for k in ks if k is not None)
        kq.them(WARNING, "ASSET_PHOTO_FALLBACK", N, "photo_card('{}') không tìm thấy ảnh ở assets/ của project hoặc kho chung — "
                "engine dùng fallback đã khai báo (không hiện ảnh) ở khung {}".format(name, ", ".join(map(str, sc))),
                "Thêm ảnh {}.jpg/.png nếu cảnh cần ảnh thật".format(name), scene=sc[0] if len(sc) == 1 else None,
                details=dict(scenes=sc))
    # tham chiếu clip("tên") tĩnh mà lấy mẫu không chạm tới (cửa sổ ngắn hoặc code không chạy)
    dong = {d.name[5:] for d in g.clip}
    for f in (project_scripts(directory) if quet_tinh else []):   # dựng một phần: không đoán clip của khung ngoài phạm vi
        if f.name.startswith("chuan_bi"):
            continue
        for m in re.finditer(r"\bclip\(\s*\w+\s*,\s*[\"']([A-Za-z0-9_]+)[\"']", f.read_text(encoding="utf-8", errors="replace")):
            ten = m.group(1)
            if ten in dong:
                continue
            dong.add(ten)
            d = directory / "build" / ("clip_" + ten)
            if not d.is_dir() and (assets / d.name).is_dir():
                d = assets / d.name
            if not d.is_dir():
                kq.them(WARNING, "ASSET_CLIP_UNVERIFIED", N, "{} gọi clip('{}') nhưng thiếu {} — lần chạy thử không chạm tới, chưa xác định có cần".format(
                    f.name, ten, rel(d)), "Kiểm tra cảnh dùng clip này; tăng --mau", path=d)
    # ảnh tư liệu ARCHIVE: pipeline tự bỏ qua kèm thông báo (fallback đã khai báo)
    # lỗi chạy cảnh không do ảnh
    for (k, typ, s), (u, exc, where) in loi_canh.items():
        if isinstance(exc, FileNotFoundError) and exc.filename and str(Path(exc.filename)) in path_loi:
            continue
        if any(str(p) in s for p in path_loi):
            continue
        if isinstance(exc, FloatingPointError):
            kq.them(ERROR, "SCENE_NAN", NC, "Khung {} có NaN/Inf ở u={:.2f}s: {}".format(k, u, s),
                    "Sửa phép tính trong hàm cảnh", scene=k, details=dict(u=round(u, 3), where=where))
        elif isinstance(exc, FileNotFoundError):
            kq.them(ERROR, "ASSET_MISSING", N, "Khung {}: thiếu tài nguyên: {}".format(k, s), "Đặt lại file bị thiếu",
                    scene=k, path=getattr(exc, "filename", None), details=dict(u=round(u, 3), where=where))
        else:
            kq.them(ERROR, "SCENE_EXCEPTION", NC, "Khung {} lỗi ở u={:.2f}s: {}: {}".format(k, u, typ, s),
                    "Sửa hàm cảnh tại {}".format(where or "scenes/scene_*.py"), scene=k, details=dict(u=round(u, 3), where=where))
    da_loi = {k for (k, _, _) in loi_canh}
    sach = [r["k"] for r in rows if r["k"] not in da_loi]
    if sach:
        kq.them(PASS, "SCENE_OK", NC, "{} khung chạy thử không lỗi".format(len(sach)), details=dict(scenes=sach))


def kiem_credit(kq, directory):
    a = directory / "assets"
    if not a.is_dir():
        return
    co_that = any(p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp", ".mp4") for p in a.rglob("*") if p.is_file())
    if co_that and not (a / "CREDIT.txt").is_file():
        kq.them(WARNING, "CREDIT_MISSING", "hinh", "assets/ có ảnh/cảnh thật nhưng thiếu assets/CREDIT.txt",
                "Ghi nguồn từng ảnh/cảnh vào assets/CREDIT.txt", path=a / "CREDIT.txt")


# =====================================================================  điều phối
_MAC_DINH = object()


def chay(du_an, mode="production", env=None, mau=61, output_root=None,
         pham_vi=None, dich=_MAC_DINH, out_dirs=None, ban_giao=None, dung_sfx=True):
    """Chạy toàn bộ preflight cho một project; không bao giờ render. Trả KetQua.

    Tham số phạm vi (render.py --preflight truyền vào; CLI preflight.py dùng mặc định = như Phase 02B):
      pham_vi  : tập số khung sẽ được dựng (None = mọi khung) — giới hạn chạy thử cảnh, mốc phụ đề, mức VOICE_MISSING
      dich     : file MP4 sẽ ghi (None = không ghi MP4 ghép) — kiểm khoá file
      out_dirs : các thư mục sẽ ghi — kiểm quyền ghi
      ban_giao : True khi dựng bản hoàn chỉnh vào outputs/ — thiếu title.txt mới là ERROR
      dung_sfx : False khi --no-sfx — bỏ kiểm SFX/NHAC vì pipeline không trộn chúng
    """
    env = env or MoiTruong()
    directory = tim_du_an(du_an)
    kq = KetQua(directory.name, mode)
    kq.pham_vi = sorted(pham_vi) if pham_vi is not None else None
    out_root = Path(output_root).resolve() if output_root else None
    if out_dirs is None:
        out_dirs = [out_root] if out_root else [THANH_PHAM, directory]
    target = (None if out_root else THANH_PHAM / (directory.name + ".mp4")) if dich is _MAC_DINH else dich
    kiem_moi_truong(kq, env, mode, out_dirs, target)
    N = "du_an"
    if not directory.is_dir() or not (directory / "video.py").is_file():
        kq.them(ERROR, "PROJECT_NOT_FOUND", N, "Không tìm thấy project {} ({} không có video.py)".format(du_an, rel(directory)),
                "Xem danh sách: python render.py --list", path=directory)
        return kq
    buf = io.StringIO()
    da_nap = False
    try:
        with contextlib.redirect_stdout(buf), nap_tam(directory) as module:
            da_nap = True
            kq.them(PASS, "PROJECT_LOAD_OK", N, "Nạp được video.py", path=directory / "video.py")
            rows = kiem_khung(kq, module)
            kiem_file_du_an(kq, directory, mode, ban_giao)
            for file, field in address_errors(directory, module=module):
                kq.them(ERROR, "V3_ADDRESS", N, f"Cách xưng hô chưa đúng ở {file.name}, {field}",
                        "Dùng mình – bạn hoặc lược đại từ. Cập nhật lời thu và phụ đề khi đổi lời.", path=file)
            if rows:
                from core import pipeline
                pipeline.configure(module, directory)
                durs = kiem_voice(kq, rows, directory, mode, bool(env.which("ffprobe")), pham_vi)
                dung = rows if pham_vi is None else [r for r in rows if r["k"] in pham_vi]
                kiem_moc(kq, directory, dung, durs, mode)
                if dung_sfx:
                    kiem_sfx_nhac(kq, module, rows, durs, directory)
                else:
                    kq.them(PASS, "SFX_NOT_USED", "am", "Lần dựng này không trộn SFX/nhạc nền (--no-sfx hoặc --preview): bỏ qua kiểm SFX/NHAC")
                rows = dung
                archive = getattr(module, "ARCHIVE", None)
                if archive and not (directory / archive).exists():
                    kq.them(WARNING, "ASSET_ARCHIVE_MISSING", "hinh", "Thiếu ảnh tư liệu ARCHIVE {} — pipeline bỏ qua (fallback đã khai báo)".format(archive),
                            path=directory / archive)
                kiem_credit(kq, directory)
                g, loi_canh = chay_canh(kq, rows, mau, directory)
                bao_hinh(kq, g, loi_canh, rows, directory, quet_tinh=pham_vi is None)
    except Exception as exc:   # lỗi khi nạp video.py: lỗi cấu hình project; lỗi sau khi nạp = lỗi preflight -> exit 3
        if da_nap:
            raise
        where = vi_tri_loi(exc, directory)
        kq.them(ERROR, "PROJECT_CONFIG_INVALID", N, "video.py không nạp được: {}: {}".format(type(exc).__name__, str(exc)[:200]),
                "Sửa {}".format(where or "video.py"), path=directory / "video.py", details=dict(where=where))
    kq.engine_output += buf.getvalue().splitlines()
    return kq


KY = {PASS: "✔", WARNING: "⚠", ERROR: "✘"}


def in_nguoi_doc(kq, file=None, chi_tiet=False):
    file = file or sys.stdout
    print("KIỂM TRA TRƯỚC KHI DỰNG — {} (chế độ {})".format(kq.du_an, kq.mode), file=file)
    if getattr(kq, "pham_vi", None) is not None:
        print("Phạm vi lần dựng: khung {}".format(", ".join(map(str, kq.pham_vi))), file=file)
    for nhom, ten in NHOM_TEN.items():
        ds = [m for m in kq.muc if m["category"] == nhom]
        if not ds:
            continue
        print("[{}]".format(ten), file=file)
        for m in ds:
            if m["status"] == PASS and not chi_tiet and m["code"] == "VOICE_OK":
                continue
            print("  {} {}  ({})".format(KY[m["status"]], m["message"], m["code"]), file=file)
            if m["status"] != PASS and m["hint"]:
                print("      → {}".format(m["hint"]), file=file)
        if not chi_tiet:
            v = sum(m["code"] == "VOICE_OK" for m in ds)
            if v:
                print("  {} {} khung có voice đọc được (thêm --chi-tiet để xem từng khung)".format(KY[PASS], v), file=file)
    j = kq.json()["summary"]
    print("KẾT QUẢ: {} — {} lỗi, {} cảnh báo, {} đạt".format(kq.status, j["errors"], j["warnings"], j["passed"]), file=file)


def cli(argv):
    ap = argparse.ArgumentParser(prog="python preflight.py",
                                 description="Kiểm tra một project trước khi dựng (không render, không sinh voice).")
    ap.add_argument("du_an", help="tên project (video_xxx) hoặc đường dẫn thư mục có video.py")
    ap.add_argument("--mode", choices=MODES, default="production",
                    help="production: dựng MP4 (cần NVENC, voice, title.txt); preview: chỉ ảnh PNG")
    ap.add_argument("--json", action="store_true", help="in JSON (duy nhất) ra stdout")
    ap.add_argument("--mau", type=int, default=61, help="số mốc chạy thử mỗi khung (mặc định 61)")
    ap.add_argument("--output-root", help="giống render.py --output-root")
    ap.add_argument("--chi-tiet", action="store_true", help="in cả các mục PASS chi tiết")
    a = ap.parse_args(argv)
    if a.mau < 2:
        ap.error("--mau phải ≥ 2")
    try:
        if a.json:
            # The production CLI combines both streams. Keep Python warnings inside the report.
            diagnostics = io.StringIO()
            with contextlib.redirect_stderr(diagnostics):
                kq = chay(a.du_an, a.mode, mau=a.mau, output_root=a.output_root)
            kq.engine_output.extend(diagnostics.getvalue().splitlines())
        else:
            kq = chay(a.du_an, a.mode, mau=a.mau, output_root=a.output_root)
    except Exception as exc:
        if a.json:
            print(json.dumps(dict(schema=SCHEMA, status="CLI_ERROR", project=a.du_an, mode=a.mode,
                                  error="{}: {}".format(type(exc).__name__, exc)), ensure_ascii=False))
        traceback.print_exc()
        return 3
    if a.json:
        print(json.dumps(kq.json(), ensure_ascii=False, indent=1))
    else:
        in_nguoi_doc(kq, chi_tiet=a.chi_tiet)
    return 1 if kq.status == ERROR else 0
