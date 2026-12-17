from .common import NEN, TOP, THU_MUC
from core.design_tokens import CX
from core.the_chu import ribbon, wipe
from core.ve_tay import BangVe, moc_khung

def khung2(img, add, u, D):
    M = moc_khung(THU_MUC, 2, D)
    b = BangVe(img, add, u, D, nen=NEN)
    wipe(img, ribbon("3 BƯỚC TRƯỚC KHI CHIA SẺ", 50), CX, TOP, u, 0.2)
    b.so_do_buoc([("tin tức", "Đọc tin"), ("tìm", "Kiểm nguồn"), ("ý tưởng", "Giải thích")], y=860, x0=210,
                 x1=870, t0=M("đọc"), co=190, khoanh=1)
    b.xong()
