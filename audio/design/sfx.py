"""SFX theo cue sheet: mỗi cue là một quyết định có lý do (từ nhấn, sự kiện hình, chuyển cảnh...), không gắn theo phụ đề.

Một cue (dict):
  mốc       như audio.design.moc (ghi thẳng trong cue: "khung"/"tu"/"t"/"t_hh"/"ranh_gioi"/"lech", hoặc "moc": {...})
  "am"      "lib:<nhóm>/<tên>" | "lib?:<nhóm>" (âm CC0 trong thư viện) | "<tên âm tổng hợp>" (46 âm của am_thanh.py)
  "tham_so" tham số cho âm tổng hợp (tuỳ chọn)
  "muc"     độ to tức thời đỉnh đích, LUFS, trong hệ quy chiếu giọng -16 LUFS (bản B: -23 … -29)
  "can"     "dau" (âm bắt đầu tại mốc) | "dinh" (đỉnh âm rơi trước mốc `lech_dinh` giây) | "cuoi" (âm kết thúc tại mốc)
  "ly_do"   vì sao có âm này (bắt buộc với cue tay: giữ kỷ luật "không nhồi SFX")
Chuyển khung: cấu hình "chuyen_khung" tự đặt một âm ở mỗi chỗ đổi khung (xoay vòng danh sách), có ngoại lệ từng chỗ.
"""
import numpy as np

from .. import am_thanh as AT
from .. import thu_vien_am as TV
from . import dsp
from .tai_nguyen import xac_minh

SR = dsp.SR
_KHOA_MOC = ("moc", "khung", "tu", "lan", "cuoi", "t", "t_hh", "ranh_gioi", "cuoi_video", "lech")

MAC_DINH = {
    "cue": [],
    "chuyen_khung": None,
    "duck_db": -3.0,
    "duck": {"attack": 0.03, "release": 0.3},
    "toi_da_10s": 3,           # cảnh báo khi một cửa sổ 10 s có nhiều cue hơn (không tính chuyển khung)
    "giu_sfx_cu": False,       # trộn thêm SFX = {...} kiểu cũ của video.py
    "tu_dong": False,          # SFX tự gắn theo thẻ chữ (pop/ding theo phụ đề) — mặc định TẮT ở v2
    "muc_mac_dinh": -26.0,
}
CHUYEN_MAC_DINH = {"am": ["lib:chuyen_canh/cinematic_woosh_sfx_01", "lib:chuyen_canh/space_swoosh_brighter_01",
                          "lib:chuyen_canh/woosh_01"],
                   "muc": -26.0, "can": "dinh", "bo_qua": [], "rieng": {}}


def cau_hinh(cfg):
    if cfg in (None, False):
        return None
    c = dict(MAC_DINH)
    c.update(cfg)
    if c["chuyen_khung"] is True:
        c["chuyen_khung"] = {}
    if isinstance(c["chuyen_khung"], dict):
        ck = dict(CHUYEN_MAC_DINH)
        ck.update(c["chuyen_khung"])
        c["chuyen_khung"] = ck
    return c


def moc_cua(cue):
    if "moc" in cue:
        return cue["moc"]
    return {k: v for k, v in cue.items() if k in _KHOA_MOC}


def lay_am(ten, tham_so=(), khoa=()):
    """(mảng (n, 2), id nguồn). Âm thư viện được ghi vào DA_DUNG để tự ghi nguồn / kiểm nền tảng."""
    if TV.la_ten_lib(ten):
        m = TV.tim_sfx(ten, *khoa)
        xac_minh(m)
        TV.DA_DUNG[m["id"]] = m
        return TV._doc_muc(m["file"]), m["id"]
    ten = ten[9:] if ten.startswith("tong_hop:") else ten
    return AT._apply_bank(AT.sound(ten, *tham_so)).astype(np.float32), "tong_hop:" + ten


def danh_sach_cue(c, bo):
    """Cue tay + cue chuyển khung -> [(giây mốc, cue đầy đủ)], sắp theo thời gian."""
    out = []
    for cue in c["cue"]:
        out.append((bo.giay(moc_cua(cue)), dict(cue, loai="tay")))
    ck = c.get("chuyen_khung")
    if ck:
        ds = ck["am"] if isinstance(ck["am"], (list, tuple)) else [ck["am"]]
        i = 0
        for k in bo.thu_tu[1:]:
            if k in ck["bo_qua"]:
                continue
            cue = {"am": ds[i % len(ds)], "muc": ck["muc"], "can": ck["can"], "ly_do": "chuyển khung -> {}".format(k)}
            cue.update(ck["rieng"].get(k, {}))
            i += 1
            out.append((bo.giay({"ranh_gioi": k}), dict(cue, loai="chuyen_khung", ranh_gioi=k)))
    out.sort(key=lambda x: x[0])
    return out


def mau_du_an(directory, name):
    """Read an explicitly credited PCM sample from the current project's assets."""
    import re
    import wave
    from pathlib import Path
    if directory is None or not re.fullmatch(r"mau:[A-Za-z0-9_-]+\.wav", name):
        raise ValueError("Tên mẫu WAV dự án không hợp lệ")
    root = Path(directory).resolve()
    folder = (root / "assets").resolve()
    file = (folder / name[4:]).resolve()
    if folder.parent != root or file.parent != folder or not file.is_file():
        raise ValueError("Thiếu mẫu trong assets của dự án")
    if name[4:] not in (folder / "CREDIT.txt").read_text(encoding="utf-8-sig").split():
        raise ValueError("Thiếu ghi công mẫu " + name)
    try:
        with wave.open(str(file), "rb") as f:
            channels = f.getnchannels()
            n = f.getnframes()
            if f.getframerate() != SR or f.getsampwidth() != 2 or channels not in (1, 2) or not 0 < n <= SR*15:
                raise ValueError("Mẫu cần PCM16 48 kHz, mono hoặc stereo, tối đa 15 s")
            data = np.frombuffer(f.readframes(n), dtype="<i2")
    except (EOFError, wave.Error) as exc:
        raise ValueError("WAV không hợp lệ") from exc
    if data.size != n*channels or not data.any():
        raise ValueError("Mẫu bị cắt hoặc câm")
    x = data.reshape(n, channels).astype(np.float32) / 32768
    return x if channels == 2 else x.repeat(2, axis=1)


def dung_track(c, bo, n, lech_dinh=0.12, *, directory=None):
    """Dải SFX (n, 2) trên một timeline liền (đuôi âm không bị cắt ở cuối khung) + bảng cue + cảnh báo."""
    buf = np.zeros((n, 2), np.float32)
    bang, canh_bao = [], []
    for t, cue in danh_sach_cue(c, bo):
        if cue["am"].startswith("mau:"):
            id_ = cue["am"]
            s = mau_du_an(directory, id_)
        else:
            s, id_ = lay_am(cue["am"], tuple(cue.get("tham_so", ())), (bo.khung_tai(t), "{:.3f}".format(t)))
        muc = cue.get("muc", c["muc_mac_dinh"])
        s = s * 10 ** ((muc - dsp.lufs_m_max(s)) / 20)
        can = cue.get("can", "dau")
        if can == "dau":
            off = 0.0
        elif can == "dinh":
            off = dsp.dinh_s(s) + cue.get("lech_dinh", lech_dinh)
        elif can == "cuoi":
            off = len(s) / SR
        else:
            raise ValueError("cue.can phải là dau | dinh | cuoi")
        i0 = int(round((t - off) * SR))
        a, b = max(0, i0), min(n, i0 + len(s))
        if b > a:
            buf[a:b] += s[a - i0:b - i0]
        if cue["loai"] == "tay" and not cue.get("ly_do") and not cue.get("ghi_chu"):
            canh_bao.append("cue {:.2f}s '{}' không có ly_do".format(t, cue["am"]))
        bang.append({"bat_dau_mau": i0, "t": round(t, 3), "bat_dau": round(i0 / SR, 3), "ket_thuc": round((i0 + len(s)) / SR, 3),
                     "am": cue["am"], "id": id_, "muc": muc, "can": can, "loai": cue["loai"],
                     "ly_do": cue.get("ly_do") or cue.get("ghi_chu", "")})
    tay = [x["t"] for x in bang if x["loai"] == "tay"]
    for i, t0 in enumerate(tay):
        so = sum(1 for t in tay[i:] if t < t0 + 10.0)
        if so > c["toi_da_10s"]:
            canh_bao.append("{} cue trong 10 s từ {:.1f}s (giới hạn {}) — cân nhắc bớt".format(so, t0, c["toi_da_10s"]))
            break
    return buf, bang, canh_bao


def sfx_cu(rows, sfx_cu_dict, auto_events, n, real_time, level, lead, gain, bat_dau):
    """SFX kiểu cũ của video.py (khi giu_sfx_cu / tu_dong) dựng trên cùng timeline liền."""
    buf = np.zeros((n, 2), np.float32)
    for r in rows:
        ev = list(sfx_cu_dict.get(r["k"], [])) + list(auto_events.get(r["k"], []))
        if not ev:
            continue
        m = int(round(r["D"] * SR)) + int(3 * SR)            # cho đuôi âm 3 s tràn sang khung sau
        tr = AT.build_track(ev, m, lambda a, rr=r: real_time(rr, a), level, lead, seed_label=str(r["k"])) * gain
        i0 = int(round(bat_dau[r["k"]] * SR))
        b = min(n, i0 + m)
        buf[i0:b] += tr[:b - i0]
    return buf


def kiem_lan_loi(bang, sfx_d, voice, nguong_db=-3.0):
    """Sàng lọc trên bus sau duck. Không kết luận che lời chỉ từ mức RMS."""
    out = []
    step = SR // 50
    for x in bang:
        a = max(0, int(x["bat_dau"] * SR))
        b = min(len(sfx_d), int(x["ket_thuc"] * SR))
        if b <= a:
            out.append("Cue ngoài timeline " + x["am"])
            continue
        p = a + int(np.argmax(np.max(np.abs(sfx_d[a:b]), axis=1)))
        lo, hi = max(0, p - 5 * step), min(len(voice), p + 10 * step)

        def power(y):
            return np.array([np.mean(y[i:min(i + step, hi)].astype(float)**2)
                             for i in range(lo, hi, step)])

        def level(q):
            return float(10 * np.log10(max(float(np.mean(q)), 1e-12)))

        v, s = power(voice), power(sfx_d)
        active = v >= 1e-4
        state = "lời rõ mức" if active.any() else ("lời nhỏ/nhiễu" if v.max() >= 1e-6 else "lặng")
        both = level(s[active]) - level(v[active]) if active.any() else None
        delta = level(s) - level(v)
        x.update(dinh_s=round(p / SR, 4), giong_dbfs=round(level(v), 1), sfx_dbfs=round(level(s), 1),
                 sfx_tru_giong_db=round(delta, 1), phan_loai=state, loi_ms=int(active.sum()) * 20,
                 chenh_khi_noi_db=None if both is None else round(both, 1))
        if (both is not None and both > nguong_db) or (delta > nguong_db and level(s) > -60):
            risk = "nguy cơ che lời" if both is not None and both > nguong_db else "nghe lại"
            out.append("{:.2f}s {} – {} ({}), SFX/giọng {:.1f}/{:.1f} dBFS".format(
                x["t"], x["am"], risk, state, level(s), level(v)))
    return out
