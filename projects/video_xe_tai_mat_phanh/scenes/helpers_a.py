"""Khung 1–4: lao xuống đèo · núi năng lượng phải đổ vào đâu · phanh "mỏi" vì nóng · để động cơ phanh giúp.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT, line
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk
from geometry.hinh_hoc import arrow3d

N_FLY = "Ảnh minh hoạ: đèo Mã Pí Lèng, Hà Giang\nCat Studio, CC BY 3.0, Wikimedia Commons"
N_MPL = "Ảnh minh hoạ: đèo Mã Pí Lèng, Hà Giang\nKhánh Hmoong, CC BY 2.0, Wikimedia Commons"
N_HV = "Ảnh minh hoạ: đèo Hải Vân\nVyacheslav Argenberg, CC BY 4.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def hien(u, t0, t1=None, f=0.4):
    return smooth(seg(u, t0, t0 + f)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - f, t1)))


def cam_theo_xe(s, xa=1.0, cao=1.0, ben=1.0):
    """Máy quay bám theo xe tải ở vị trí s trên đường đèo."""
    p = G.duong(s)
    d = G.huong(s)
    n = np.array([-d[2], 0, d[0]])
    eye = p - d * 4.5 * xa + n * 3.2 * ben + np.array([0, 2.6 * cao, 0])
    return lk(tuple(eye), tuple(p + d * 1.5 + np.array([0, 0.4, 0])), 40)


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Đầu [tháng 11],",
    "một xe khách [nghi mất phanh]",
    "khi đổ đèo ở [Lào Cai],",
    "lao vào [ô tô con] phía trước.",
    "Đầu [tháng 2],",
    "một xe tải [nghi mất phanh]",
    "trên đèo [Đá Trắng] ở Phú Thọ,",
    "rồi [đâm vào vách núi].",
    "Nếu phanh [vẫn còn đó],",
    "vì sao chúng lại có thể [không ăn]?",
])


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Một xe tải [30 tấn]",
    "đổ xuống con đèo cao [300 mét]",
    "mang theo năng lượng",
    "đủ [đun sôi] hơn [200 lít nước].",
    "Muốn giữ tốc độ,",
    "toàn bộ năng lượng đó",
    "phải [biến thành nhiệt] ở đâu đó.",
    "Nếu chỉ [dồn vào phanh],",
    "các tang trống phanh",
    "có thể bị nung lên [hàng trăm độ].",
])


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Khi quá nóng,",
    "[tang trống] bằng gang [nở ra],",
    "rời xa [má phanh].",
    "Vật liệu má phanh cũng biến đổi,",
    "ma sát [giảm hẳn].",
    "Tài xế [đạp càng mạnh],",
    "xe [càng ít chậm lại].",
    "Người ta gọi đó là [phanh bị mỏi].",
    "Với xe phanh hơi,",
    "rà phanh liên tục",
    "còn làm [hao hụt hơi nén].",
])


def mui_ten(img, x0, y0, x1, y1, color, w=14, a=1.0):
    line(img, (x0, y0), (x1, y1), color, width=w, a=a)
    d = np.array([x1 - x0, y1 - y0], float)
    L = np.linalg.norm(d)
    if L < 1:
        return
    d /= L
    n = np.array([-d[1], d[0]])
    for sg in (-1, 1):
        q = np.array([x1, y1]) - d * 34 + n * 24 * sg
        line(img, (x1, y1), tuple(q), color, width=w, a=a)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Vì thế, tài xế được dạy",
    "về [số thấp] ngay từ [đỉnh đèo],",
    "để [động cơ ghìm xe lại],",
    "phanh chỉ là [phần hỗ trợ].",
    "Khi cần, đạp phanh [dứt khoát]",
    "cho xe chậm hẳn",
    "rồi [nhả ra] cho phanh nguội,",
    "[không rà phanh] suốt cả con dốc.",
    "Và đừng chờ xe [đã lao nhanh]",
    "mới cố [về số].",
])
