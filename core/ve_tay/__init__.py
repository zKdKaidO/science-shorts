"""Doodle vẽ tay trên GPU — hình minh hoạ dự phòng (icon nét, hình phác, biểu đồ, sơ đồ) vẽ dần, trên nền tối
của kênh hoặc nền giấy. Chữ vẫn dùng the_chu / typography.
Hướng dẫn đầy đủ: examples/doodle/SKILL.md. API chính: BangVe (core/ve_tay/bang.py)."""
from ..engine import ROOT
from . import bang as _bang
from .bang import GIAY, MUC, NHAN, TO_NHAT, CANH_BAO, BangVe, Muc, giay
from .moc import moc_khung
from .doodle import (TU_KHOA, bieu_do_cot, bieu_do_duong, bieu_do_tron, doodle, hang_icon, so_do_buoc,
                     tim_tu_khoa)

F_DAM = str(ROOT / "assets/fonts" / "BeVietnamPro-Black.ttf")       # số liệu, tiêu đề (OFL)
F_TAY = str(ROOT / "assets/fonts" / "PatrickHand-Regular.ttf")      # chữ viết tay, chú thích (OFL)
_bang.F_DAM, _bang.F_TAY = F_DAM, F_TAY

__all__ = ["BangVe", "Muc", "giay", "moc_khung", "doodle", "tim_tu_khoa", "TU_KHOA", "hang_icon", "bieu_do_cot",
           "bieu_do_duong", "bieu_do_tron", "so_do_buoc", "GIAY", "MUC", "NHAN", "TO_NHAT", "CANH_BAO", "F_DAM",
           "F_TAY"]
