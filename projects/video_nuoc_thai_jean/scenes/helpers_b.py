"""Khung 5–8: màu nhuộm che nắng · chất đã "no" · trơ nên không biến mất · thủ phạm cũng là thuốc chữa."""
import math

from audio.am_thanh import impact_shake
from core.engine import RECT, W, circle, line
from core.hoat_hinh import out_back
from core.khong_gian import cam_path
from core.the_chu import chip, formula_card, phu_de, phu_de_in, pop_in  # noqa: F401
from core.ve_tay import BangVe
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk


def t(ds, i):
    return ds[i][1]


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Vậy thuốc nhuộm [vô can]?",
    "[Không].",
    "Nước đậm màu [chắn mất nắng],",
    "tảo và cây dưới nước",
    "[không quang hợp được],",
    "nên không làm ra [ô-xi mới].",
    "Thí nghiệm còn cho thấy",
    "thuốc nhuộm chàm [làm tổn thương mang cá].",
    "Tinh bột [rút cạn ô-xi],",
    "còn màu nhuộm [khoá luôn vòi nạp].",
])


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Giờ tới [xưởng nhựa].",
    "Trong hoá học, có những chất [đã no],",
    "chẳng buồn [phản ứng].",
    "Như [CO₂]:",
    "các-bon đã [nắm đủ ô-xi],",
    "nên [không cháy được nữa].",
    "Còn [CO] thì [thiếu ô-xi],",
    "vẫn cháy được,",
    "lại [bám rất chặt vào máu]",
    "nên [cực độc].",
    "[Túi ni lông] cũng thuộc nhóm hiền,",
    "[gần như trơ].",
    "Nhưng hiền [chưa chắc đã vô hại].",
])


def co2(s3, p, u, a=1.0, r=0.32, rot=0.0, tay=0.0):
    """CO₂ lớn: C giữa, hai O hai bên, liên kết đôi. tay > 0: CO (một bên trống, tay vươn ra)."""
    import numpy as np
    p = np.asarray(p, float)
    d = np.array([math.cos(rot), 0.15 * math.sin(u * 0.7), math.sin(rot)])
    d /= np.linalg.norm(d)
    s3.sphere(tuple(p), r, G.C_C, a=a)
    o1 = p - d * r * 2.1
    s3.sphere(tuple(o1), r * 0.92, G.C_O, a=a)
    for k in (-1, 1):
        off = np.array([0, k * r * 0.18, 0])
        s3.line(tuple(p + off - d * r * 0.8), tuple(o1 + off + d * r * 0.7), (0.9, 0.9, 0.95), width=r * 0.12, a=a)
    if tay <= 0:
        o2 = p + d * r * 2.1
        s3.sphere(tuple(o2), r * 0.92, G.C_O, a=a)
        for k in (-1, 1):
            off = np.array([0, k * r * 0.18, 0])
            s3.line(tuple(p + off + d * r * 0.8), tuple(o2 + off - d * r * 0.7), (0.9, 0.9, 0.95), width=r * 0.12, a=a)
    else:                                                      # "tay" trống
        q = p + d * r * (1.0 + 0.9 * tay)
        s3.line(tuple(p + d * r * 0.8), tuple(q), (1.3, 0.85, 0.3), width=r * 0.16, a=a)
        s3.sphere(tuple(q), r * 0.18, (1.4, 0.9, 0.3), a=a)


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Chính vì [trơ],",
    "vi khuẩn gần như [không ăn nổi nhựa].",
    "Khi bị [xay và rửa],",
    "nhựa vỡ thành [hạt li ti]",
    "trôi theo nước.",
    "Ở một nhà máy tái chế [tại Anh],",
    "các nhà khoa học ước tính:",
    "nếu [không lọc],",
    "lượng vi nhựa thoát ra",
    "có thể lên tới [mười ba phần trăm]",
    "lượng nhựa đem vào.",
])
CHON13 = sorted(range(100), key=lambda i: G.hsh(i, 31))[:13]


# =====================================================================  KHUNG 8
PD8 = G.cum(0.2, [
    "Hay nhất là [thuốc chữa]",
    "lại chính là [đám vi khuẩn kia].",
    "Nhốt chúng [trong bể],",
    "[bơm không khí] cho đủ thở,",
    "chúng sẽ [ăn gần hết tinh bột]",
    "trước khi nước ra kênh.",
    "Màu và hạt nhựa",
    "thì phải [lọc riêng].",
    "Vậy nên hãy nhớ:",
    "ô nhiễm [không chỉ là chất độc].",
    "Đôi khi, nó là một thứ [hiền lành],",
    "[quá nhiều] và [sai chỗ].",
])
BAC8 = [(2.0 * (G.hsh(i, 41) - 0.5) * 1.6, 1.6 * (G.hsh(i, 42) - 0.5) * 1.3, 1.2 * (G.hsh(i, 43) - 0.5)) for i in range(14)]
HAT8 = [(2.0 * (G.hsh(i, 44) - 0.5) * 1.7, 1.6 * (G.hsh(i, 45) - 0.5) * 1.4, 1.2 * (G.hsh(i, 46) - 0.5)) for i in range(26)]
