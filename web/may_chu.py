"""Bảng điều khiển science-shorts: server nhỏ chạy trên máy (chỉ nghe 127.0.0.1).

Chạy:   py -3.9 web/may_chu.py            → http://127.0.0.1:8765
Từ xa:  Cloudflare Tunnel trỏ shorts.zkd.id.vn → 127.0.0.1:8765, khoá bằng Cloudflare Access (xem docs/workflow/dashboard.md).

Trang ĐỌC dữ liệu project (tin, đề xuất, kịch bản, video), GHI yêu cầu vào hàng đợi `data/requests/cho/`,
và ghi dấu "đã đăng" (web/da_dang.py); mp4 đã đăng được tự xoá khi tới hẹn.
Không chạy lệnh, không gọi AI. Claude xử lý hàng đợi khi người dùng nhắn "làm việc trên web"
(quy trình: docs/workflow/queue.md).
Chỉ dùng thư viện chuẩn Python 3.9.
"""

import json
import mimetypes
import os
import re
import sys
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

if __package__:
    from . import da_dang
else:
    import da_dang

GOC = Path(__file__).resolve().parent.parent
if not __package__:
    sys.path.insert(0, str(GOC))
from core.projects import viewing_path

WEB = Path(__file__).resolve().parent
DU_AN = GOC / "projects"
TIN = GOC / "data/news"
DE_XUAT = GOC / "data/proposals"
HANG = GOC / "data/requests"
CHO, XONG = HANG / "cho", HANG / "xong"
CONG = int(os.environ.get("SHORTS_PORT", "8765"))
BO_QUA_VIDEO = {"template", "demo"}
LOAI = {"cham_diem", "chon_tin", "chon_de_xuat", "duyet_kich_ban", "gop_y", "phien_am", "khac"}
TEN_HOP_LE = re.compile(r"^video_[a-z0-9_]{1,60}$")
NGAY_HOP_LE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FILE_DX = re.compile(r"^de_xuat_chu_de_\d{4}-\d{2}-\d{2}\.md$")
KHOA = threading.Lock()

if sys.stdout is None:                      # chạy bằng pythonw
    sys.stdout = sys.stderr = open(os.devnull, "w")
else:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# ---------------------------------------------------------------- dữ liệu
def doc(p):
    try:
        return Path(p).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def ngay_tin():
    return sorted((p.stem[4:] for p in TIN.glob("tin_*.jsonl") if NGAY_HOP_LE.match(p.stem[4:])), reverse=True)


def tin_ngay(ngay):
    out = []
    for line in doc(TIN / ("tin_%s.jsonl" % ngay)).splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def ds_de_xuat():
    return sorted((p.name for p in DE_XUAT.glob("de_xuat_chu_de_*.md")), reverse=True)


def yeu_cau(thu_muc, n=200):
    out = []
    for p in sorted(thu_muc.glob("*.json"), reverse=True)[:n]:
        try:
            d = json.loads(doc(p))
            d["_file"] = p.name
            out.append(d)
        except ValueError:
            pass
    return out


def thong_tin_video(d, so):
    ten = d.name[6:]
    kb = doc(d / "script.txt")
    dong1 = kb.splitlines()[0] if kb else ""
    tieu_de = re.sub(r"^#\s*", "", dong1).split("—")[0].strip() or ten
    co_khung = "### Khung" in kb
    output = da_dang.THANH_PHAM / (d.name + ".mp4")
    mp4 = viewing_path(output)
    muc = so.get(d.name) or {}
    dang = da_dang.con_hieu_luc(muc, mp4)
    so_voice = len(list((d / "voice").glob("khung_[0-9][0-9].*"))) if (d / "voice").exists() else 0
    cho_duyet = any(y.get("loai") == "duyet_kich_ban" and y.get("ten") == d.name for y in yeu_cau(CHO))
    if dang:
        tt = "da_dang"
    elif mp4.exists():
        tt = "xong"
    elif not co_khung:
        tt = "moi"
    elif "chờ duyệt" in dong1:
        tt = "cho_duyet"
    else:
        tt = "dang_dung"
    tt_mp4 = mp4.stat() if mp4.exists() else None
    return {
        "ten": d.name, "tieu_de": tieu_de, "trang_thai": tt, "dong_dau": dong1,
        "so_khung": kb.count("### Khung"), "so_voice": so_voice, "da_bam_duyet": cho_duyet,
        "reference": mp4 != output, "mp4": bool(tt_mp4), "mp4_mb": round(tt_mp4.st_size / 1e6, 1) if tt_mp4 else 0,
        "mp4_luc": datetime.fromtimestamp(tt_mp4.st_mtime).strftime("%d/%m %H:%M") if tt_mp4 else "",
        "sua_luc": datetime.fromtimestamp((d / "script.txt").stat().st_mtime).strftime("%d/%m %H:%M")
        if (d / "script.txt").exists() else "",
        "tieu_de_dang": doc(d / "title.txt"),
        "dang_luc": muc.get("dang_luc", "") if dang else "",
        "xoa_luc": (muc.get("xoa_luc") or "") if dang else "",
        "da_xoa": (muc.get("da_xoa") or "") if dang else "",
        "_moc": max([q.stat().st_mtime for q in (d / "script.txt", mp4) if q.exists()] or [0]),
    }


def ds_video():
    so = da_dang.doc_so()
    out = [thong_tin_video(d, so) for d in sorted(DU_AN.glob("video_*")) if d.is_dir() and d.name not in BO_QUA_VIDEO]
    out.sort(key=lambda v: v["_moc"], reverse=True)
    return out


def ghi_yeu_cau(d):
    loai = d.get("loai")
    if loai not in LOAI:
        raise ValueError("loại yêu cầu không hợp lệ")
    sach = {"loai": loai, "luc": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "trang_thai": "cho"}
    for k in ("ngay", "link", "tieu_de", "nguon", "file", "so", "ten", "khung", "ghi_chu", "tu", "cach_doc"):
        v = d.get(k)
        if v is None:
            continue
        v = str(v)[:4000]
        sach[k] = v
    if "ten" in sach and not TEN_HOP_LE.match(sach["ten"]):
        raise ValueError("tên video không hợp lệ")
    CHO.mkdir(parents=True, exist_ok=True)
    XONG.mkdir(parents=True, exist_ok=True)
    with KHOA:
        ten = "%s_%s.json" % (datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3], loai)
        (CHO / ten).write_text(json.dumps(sach, ensure_ascii=False, indent=2), encoding="utf-8")
    return ten


def huy_yeu_cau(ten):
    if not re.match(r"^[0-9_]+[a-z_]+\.json$", ten):
        raise ValueError("tên file không hợp lệ")
    p = CHO / ten
    if p.exists():
        p.unlink()


# ---------------------------------------------------------------- HTTP
class XuLy(BaseHTTPRequestHandler):
    server_version = "ScienceShorts/1.0"

    def log_message(self, fmt, *args):
        pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def _loi(self, code, msg):
        self._json({"loi": msg}, code)

    def _file(self, p, ctype=None):
        if not p.is_file():
            return self._loi(404, "không có")
        size = p.stat().st_size
        ctype = ctype or mimetypes.guess_type(str(p))[0] or "application/octet-stream"
        rng = self.headers.get("Range")
        start, end = 0, size - 1
        if rng:
            m = re.match(r"bytes=(\d*)-(\d*)", rng)
            if m:
                if m.group(1):
                    start = int(m.group(1))
                    if m.group(2):
                        end = min(int(m.group(2)), size - 1)
                elif m.group(2):
                    start = max(0, size - int(m.group(2)))
            if start > end:
                self.send_response(416)
                self.send_header("Content-Range", "bytes */%d" % size)
                self.end_headers()
                return
            self.send_response(206)
            self.send_header("Content-Range", "bytes %d-%d/%d" % (start, end, size))
        else:
            self.send_response(200)
        n = end - start + 1
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(n))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        with open(p, "rb") as f:
            f.seek(start)
            while n > 0:
                chunk = f.read(min(1 << 20, n))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    return
                n -= len(chunk)

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        try:
            if path in ("/", "/index.html"):
                return self._file(WEB / "index.html", "text/html; charset=utf-8")
            if path in ("/app.js", "/style.css"):
                return self._file(WEB / path[1:])
            if path == "/api/tong_quan":
                cho = yeu_cau(CHO)
                ngay = ngay_tin()
                return self._json({"ngay_tin": ngay, "de_xuat": ds_de_xuat(), "so_cho": len(cho),
                                   "so_tin_moi_nhat": len(tin_ngay(ngay[0])) if ngay else 0,
                                   "bay_gio": datetime.now().strftime("%Y-%m-%d %H:%M")})
            m = re.match(r"^/api/tin/(\d{4}-\d{2}-\d{2})$", path)
            if m:
                return self._json(tin_ngay(m.group(1)))
            m = re.match(r"^/api/de_xuat/([^/]+)$", path)
            if m and FILE_DX.match(m.group(1)):
                return self._json({"file": m.group(1), "noi_dung": doc(DE_XUAT / m.group(1))})
            if path == "/api/video":
                return self._json(ds_video())
            m = re.match(r"^/api/kich_ban/([^/]+)$", path)
            if m and TEN_HOP_LE.match(m.group(1)) and (DU_AN / m.group(1)).is_dir():
                d = DU_AN / m.group(1)
                return self._json({"ten": d.name, "noi_dung": doc(d / "script.txt"),
                                   "tieu_de_dang": doc(d / "title.txt")})
            if path == "/api/yeu_cau":
                return self._json({"cho": yeu_cau(CHO), "xong": yeu_cau(XONG, 60)})
            if path == "/api/phien_am":
                return self._json({"noi_dung": doc(GOC / "pronunciation.txt")})
            m = re.match(r"^/media/([^/]+)\.mp4$", path)
            if m and TEN_HOP_LE.match(m.group(1)):
                return self._file(viewing_path(da_dang.mp4_cua(m.group(1))), "video/mp4")
            return self._loi(404, "không có")
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self):
        # chống CSRF: trình duyệt khác trang không gửi được header tự đặt nếu không qua CORS (server không cho phép)
        if self.headers.get("X-Shorts") != "1":
            return self._loi(403, "thiếu header")
        path = urlparse(self.path).path
        n = int(self.headers.get("Content-Length") or 0)
        if n > 64 * 1024:
            return self._loi(413, "quá lớn")
        try:
            d = json.loads(self.rfile.read(n).decode("utf-8") or "{}")
        except ValueError:
            return self._loi(400, "JSON hỏng")
        try:
            if path == "/api/yeu_cau":
                return self._json({"ok": True, "file": ghi_yeu_cau(d)})
            if path == "/api/da_dang":
                ngay = d.get("giu_ngay")
                if type(ngay) is not int:
                    raise ValueError("thời gian giữ không hợp lệ")
                da_dang.danh_dau(str(d.get("ten", "")), ngay)
                return self._json({"ok": True})
            if path == "/api/bo_da_dang":
                da_dang.bo_danh_dau(str(d.get("ten", "")))
                return self._json({"ok": True})
            if path == "/api/huy":
                huy_yeu_cau(str(d.get("file", "")))
                return self._json({"ok": True})
        except ValueError as e:
            return self._loi(400, str(e))
        return self._loi(404, "không có")


def tu_don():
    """Mỗi 10 phút: xoá mp4 đã đăng và đã tới hẹn."""
    while True:
        try:
            da_dang.don()
        except Exception as e:                  # ổ đĩa lỗi tạm thời: lần sau thử lại
            print("tu_don:", repr(e), file=sys.stderr, flush=True)
        time.sleep(600)


def main():
    CHO.mkdir(parents=True, exist_ok=True)
    XONG.mkdir(parents=True, exist_ok=True)
    for _ in range(30):                     # cổng có thể đang bận ngay sau khi khởi động lại
        try:
            srv = ThreadingHTTPServer(("127.0.0.1", CONG), XuLy)
            break
        except OSError:
            time.sleep(2)
    else:
        raise SystemExit("Cổng %d đang bận" % CONG)
    srv.daemon_threads = True
    threading.Thread(target=tu_don, daemon=True).start()
    print("science-shorts dashboard: http://127.0.0.1:%d" % CONG, flush=True)   # ASCII: stdout ẩn có thể là cp1252
    srv.serve_forever()


if __name__ == "__main__":
    try:
        main()
    except BaseException:                       # chạy ẩn (pythonw): ghi lỗi ra file để còn biết vì sao dừng
        import traceback
        with open(WEB / "loi_web.txt", "a", encoding="utf-8") as f:
            f.write("--- %s\n" % datetime.now().isoformat(timespec="seconds"))
            traceback.print_exc(file=f)
        raise
