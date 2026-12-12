"""Sổ "đã đăng" và việc tự xoá mp4 sau khi đăng.

Người dùng bấm "Đã đăng" trên web → ghi vào thanh_pham/da_dang.json kèm giờ hẹn xoá.
Tới giờ hẹn, chỉ xoá đúng file thanh_pham/video_<ten>.mp4. Kịch bản, code và giọng trong du_an/ giữ nguyên
nên vẫn dựng lại được. Không bao giờ xoá video chưa đánh dấu, hoặc bản dựng lại sau khi đánh dấu.
"""
import json
import os
import re
import threading
from datetime import datetime, timedelta
from pathlib import Path

THANH_PHAM = Path(__file__).resolve().parent.parent / "thanh_pham"
TEN_HOP_LE = re.compile(r"^video_[a-z0-9_]{1,60}$")
NGAY_GIU = (0, 1, 3, 7)       # 0 = không tự xoá
KHOA = threading.Lock()
DANG = "%Y-%m-%d %H:%M:%S"


def mp4_cua(ten, thu_muc=None):
    if not TEN_HOP_LE.match(ten):
        raise ValueError("tên video không hợp lệ")
    return (thu_muc or THANH_PHAM) / (ten + ".mp4")


def doc_so(thu_muc=None):
    try:
        so = json.loads(((thu_muc or THANH_PHAM) / "da_dang.json").read_text(encoding="utf-8"))
        return so if isinstance(so, dict) else {}
    except (OSError, ValueError):
        return {}


def _ghi_so(so, thu_muc):
    p = (thu_muc or THANH_PHAM) / "da_dang.json"
    tam = p.with_suffix(".tam")
    tam.write_text(json.dumps(so, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tam, p)


def con_hieu_luc(muc, mp4):
    """Dấu "đã đăng" chỉ đúng với bản mp4 có trước lúc đánh dấu; dựng lại thì phải đánh dấu lại."""
    if not muc:
        return False
    try:
        sua = datetime.fromtimestamp(mp4.stat().st_mtime)
    except OSError:
        return True               # file đã xoá: vẫn nhớ là đã đăng
    if muc.get("da_xoa"):
        return False              # đã xoá mà nay lại có file: bản dựng mới
    return sua <= datetime.strptime(muc["dang_luc"], DANG) + timedelta(seconds=1)


def danh_dau(ten, giu_ngay, thu_muc=None, bay_gio=None):
    mp4 = mp4_cua(ten, thu_muc)
    if giu_ngay not in NGAY_GIU:
        raise ValueError("thời gian giữ không hợp lệ")
    if not mp4.is_file():
        raise ValueError("không thấy file video")
    nay = bay_gio or datetime.now()
    with KHOA:
        so = doc_so(thu_muc)
        so[ten] = {"dang_luc": nay.strftime(DANG),
                   "xoa_luc": (nay + timedelta(days=giu_ngay)).strftime(DANG) if giu_ngay else None}
        _ghi_so(so, thu_muc)


def bo_danh_dau(ten, thu_muc=None):
    mp4_cua(ten, thu_muc)
    with KHOA:
        so = doc_so(thu_muc)
        if (so.get(ten) or {}).get("da_xoa"):
            raise ValueError("file đã xoá, không hoàn tác được")
        if so.pop(ten, None):
            _ghi_so(so, thu_muc)


def don(thu_muc=None, bay_gio=None):
    """Xoá mp4 đã tới hẹn. Trả về danh sách tên đã xoá."""
    nay = bay_gio or datetime.now()
    da_xoa = []
    with KHOA:
        so = doc_so(thu_muc)
        for ten, muc in so.items():
            try:
                mp4 = mp4_cua(ten, thu_muc)
                if muc.get("da_xoa") or not muc.get("xoa_luc") or not mp4.is_file():
                    continue
                if nay < datetime.strptime(muc["xoa_luc"], DANG) or not con_hieu_luc(muc, mp4):
                    continue
                mp4.unlink()
            except (OSError, ValueError, KeyError, AttributeError):
                continue          # file đang mở hoặc dòng hỏng: để lần sau, không đoán
            muc["da_xoa"] = nay.strftime(DANG)
            da_xoa.append(ten)
        if da_xoa:
            _ghi_so(so, thu_muc)
    return da_xoa
