from .common import NEN, TOP, THU_MUC
from core.design_tokens import CX
from core.the_chu import chip, pop_in, ribbon, wipe
from core.ve_tay import BangVe, moc_khung

def khung3(img, add, u, D):
    M = moc_khung(THU_MUC, 3, D)
    b = BangVe(img, add, u, D, nen=NEN)
    wipe(img, ribbon("CAO NHẤT: THÁNG 4", 52), CX, TOP, u, 0.2)
    b.bieu_do_cot([3.1, 4.6, 3.9, 6.0, 5.2], 150, 620, 930, 1180, t0=0.3, nhan=["T1", "T2", "T3", "T4", "T5"],
                  dur_cot=0.32)
    pop_in(img, chip("gần gấp đôi tháng 1", 40), CX, 1360, u, M("gấp đôi"))
    b.xong()
