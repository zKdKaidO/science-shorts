from .common import NEN, TOP, THU_MUC
from core.design_tokens import CX
from core.the_chu import ribbon, wipe
from core.typography import count, line
from core.ve_tay import BangVe, moc_khung

def khung1(img, add, u, D):
    M = moc_khung(THU_MUC, 1, D)
    b = BangVe(img, add, u, D, nen=NEN)
    wipe(img, ribbon("CỨ 7 NGƯỜI", 56), CX, TOP, u, 0.2)
    count(img, 0, 3, CX, 560, u, M("ba người"), dur=0.8, unit="trên 7 người", color=b.NHAN)
    b.hang_icon("user", 7, 3, CX, 960, co=200, so_cot=4, t0=M("bảy"), nhip=0.18)
    line(img, "số liệu minh hoạ", CX, 1330, u, M("minh hoạ"), style="h2", color=b.PHU)
    b.xong()
