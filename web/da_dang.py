"""Sổ đánh dấu nội bộ. Giữ dấu cũ, không lập lịch hay xóa MP4."""
import json
import os
import re
import threading
from datetime import datetime, timedelta
from pathlib import Path

THANH_PHAM = Path(__file__).resolve().parent.parent / "outputs"
TEN_HOP_LE = re.compile(r"^video_[a-z0-9_]{1,60}$")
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


def danh_dau(ten, giu_ngay=0, thu_muc=None, bay_gio=None):
    mp4 = mp4_cua(ten, thu_muc)
    if giu_ngay != 0:
        raise ValueError("Đã ngừng hẹn xóa. Tải lại dashboard.")
    if not mp4.is_file():
        raise ValueError("không thấy file video")
    nay = bay_gio or datetime.now()
    with KHOA:
        so = doc_so(thu_muc)
        so[ten] = {"dang_luc": nay.strftime(DANG)}
        _ghi_so(so, thu_muc)


def bo_danh_dau(ten, thu_muc=None):
    mp4_cua(ten, thu_muc)
    with KHOA:
        so = doc_so(thu_muc)
        if (so.get(ten) or {}).get("da_xoa"):
            raise ValueError("file đã xoá, không hoàn tác được")
        if so.pop(ten, None):
            _ghi_so(so, thu_muc)
