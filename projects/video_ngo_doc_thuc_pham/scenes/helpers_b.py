"""Khung 5–7: vì sao bữa ăn đông người dễ ngộ độc · lây chéo từ thớt và dao · năm chìa khoá của WHO."""

import math

from core.engine import RECT
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk
from .helpers_a import hien, t, ve_ban


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Đó là lý do [bếp tập thể]",
    "và hàng quán đông khách",
    "dễ xảy ra ngộ độc.",
    "Để kịp giờ, đồ ăn được [nấu từ rất sớm],",
    "bày ra nhiệt độ phòng [hàng giờ liền],",
    "chia ra [hàng trăm phần].",
    "Chỉ [một nồi] bị nhiễm,",
    "[hàng trăm người] cùng bị ngộ độc một lúc.",
])

LUOI = [(c, r) for r in range(8) for c in range(12)]


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Ở nhà, đường lây hay gặp nhất",
    "là [lây chéo]:",
    "cùng [một con dao], [một cái thớt]",
    "vừa thái [thịt sống],",
    "lại thái tiếp [đồ chín] ăn ngay.",
    "Vi khuẩn trên thịt sống,",
    "đáng lẽ [sẽ chết khi nấu],",
    "nay chuyển thẳng sang món",
    "[không cần nấu] nữa.",
])


def _cham_thot(s3, u, t0, n, a=1.0):
    """Chấm vi khuẩn bám trên mặt thớt (xuất hiện dần từ t0)."""
    for i in range(n):
        k = hien(u, t0 + 0.05 * i, None, 0.2)
        if k > 0.01:
            s3.sphere((-0.9 + 1.8 * G.hsh(i, 61), 0.19, -0.6 + 1.2 * G.hsh(i, 62)), 0.045, G.C_VK, a=a * k)


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Tổ chức Y tế Thế giới",
    "tóm lại [năm chìa khoá]:",
    "[giữ sạch],",
    "[tách riêng] sống và chín,",
    "[nấu chín kỹ],",
    "giữ đồ ăn ở [nhiệt độ an toàn],",
    "và dùng [nước, nguyên liệu an toàn].",
    "Hâm lại thì đun cho [nóng đều tới sôi].",
    "Nếu [nhiều người] cùng nôn, đau bụng",
    "sau một bữa ăn,",
    "hãy đến [cơ sở y tế]",
    "và [báo cho y tế] địa phương.",
])

CHIA = ["[1] giữ sạch", "[2] tách sống, chín", "[3] nấu chín kỹ", "[4] nhiệt độ an toàn", "[5] nước, nguyên liệu sạch"]
MAU_CHIA = [(0.45, 0.85, 1.25), (0.35, 1.0, 0.5), (1.3, 0.45, 0.15), (1.25, 0.95, 0.3), (0.35, 0.65, 1.3)]


def chu_thap(img, x, y, r, a=1.0):
    if a > 0.01:
        img.put(RECT, x, y, r * 1.15, r * 1.15, (0.97, 0.97, 0.97), a * 0.95)
        img.put(RECT, x, y, r * 0.28, r * 0.85, (0.9, 0.12, 0.14), a)
        img.put(RECT, x, y, r * 0.85, r * 0.28, (0.9, 0.12, 0.14), a)
