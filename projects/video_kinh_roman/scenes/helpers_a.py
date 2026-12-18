"""Khung 1–4: mười triệu đốm sáng · thiên hà hàng xóm · nhấp nháy giả và thật · mờ vì yếu hay vì xa.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp 3,5 tiếng/giây, xem script.txt)."""

import math

import numpy as np

from core.engine import circle, line, polyline, add_glow
from core.hoat_hinh import in_out_sine, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import formula_card, pop_in
from geometry.hinh_hoc import cylinder_mesh, sphere_mesh
from .. import visuals as G
from ..visuals import Rx, Ry, Rz, S, T, seg, smooth


def lk(eye, tgt, fov=38, sy=0.0):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov, sy=sy)


def khoanh(img, x, y, r, u, t0, t1=None, mau=(1.0, 0.84, 0.30)):
    """Vòng tròn khoanh một vật, thu nhỏ dần về đúng chỗ."""
    if u < t0 or (t1 is not None and u > t1):
        return
    p = out_cubic(seg(u, t0, t0 + 0.5))
    circle(img, (x, y), r * (2.2 - 1.2 * p), mau, width=6, a=p)


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Mỗi [đốm nhỏ] trong bức ảnh này",
    "là [một ngôi sao].",
    "Kính thiên văn [Roman] của NASA",
    "vừa chụp hơn [10 triệu] ngôi sao",
    "ở một [thiên hà hàng xóm].",
    "Trong đó có những ngôi [nhấp nháy đều đặn],",
    "và nhờ [sao nhấp nháy],",
    "ta đo được [khoảng cách] trong vũ trụ.",
])


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Thiên hà đó là [Đám Mây Magellan Lớn],",
    "đang bay [quanh Ngân Hà] của chúng ta.",
    "Nó cách ta khoảng [160.000 năm ánh sáng].",
    "Nghĩa là ánh sáng trong ảnh",
    "đã lên đường từ [160.000 năm trước].",
])
TD = np.array([0.0, 0.0, 2.2])          # Trái Đất trong đĩa Ngân Hà (minh hoạ)
QD_R, QD_N = 7.0, 0.75


def vt_lmc(g):
    return np.array([QD_R * math.cos(g), QD_R * math.sin(QD_N) * math.sin(g), QD_R * math.cos(QD_N) * math.sin(g)])


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Sao trên trời đêm [lấp lánh]",
    "là do [không khí] Trái Đất làm lệch ánh sáng.",
    "Ra ngoài vũ trụ thì [hết].",
    "Nhưng có những ngôi sao [đổi độ sáng thật].",
    "Ví dụ [hai ngôi sao] quay quanh nhau:",
    "mỗi lần [ngôi này che ngôi kia],",
    "ánh sáng lại [tụt xuống].",
])
XS, YT = 300.0, 1010.0                 # cột tia sáng, mặt đất


def _khi_quyen(img, add, u, a):
    """Mặt cắt: sao ở trên, dải không khí, tia sáng ngoằn ngoèo xuống kính dưới đất; bên phải tia đi thẳng."""
    for i in range(34):                            # dải không khí đậm dần xuống dưới
        y0 = 670 + i * 10.1
        k = i / 33
        img.quad((0, y0), (1080, y0), (1080, y0 + 10.6), (0, y0 + 10.6),
                 (0.05 + 0.08 * k, 0.16 + 0.20 * k, 0.36 + 0.34 * k), a * (0.10 + 0.75 * k))
    img.quad((0, YT), (1080, YT), (1080, 1920), (0, 1920), (0.02, 0.035, 0.06), a)
    for i in range(5):                             # luồng khí nóng lạnh trôi ngang
        P = [(x, 710 + 62 * i + 16 * math.sin(x / 90 + u * (1.3 + 0.2 * i) + i * 2)) for x in range(-20, 1101, 40)]
        polyline(img, P, (0.55, 0.78, 1.0), 4, 0.20 * a)
    # tia trái: thẳng tới khí quyển rồi lung lay
    P = []
    for j in range(46):
        y = 560 + (YT - 45 - 560) * j / 45
        g = max(0.0, (y - 690) / (YT - 690))
        P.append((XS + g * (34 * math.sin(y / 38 + 6.1 * u) + 22 * math.sin(y / 23 - 8.3 * u)), y))
    polyline(img, P, (1.0, 0.92, 0.65), 5, 0.9 * a)
    nh = 0.62 + 0.38 * math.sin(13 * u) * math.sin(7.7 * u + 1)
    for x, k in ((XS, nh),):
        add_glow(add, x, 520, 230, tuple(a * (0.35 + 0.65 * k) * c for c in (0.9, 0.85, 0.7)))
        add_glow(add, x, 520, 70, (a, a, a))
        for d in range(4):
            ang = d * math.pi / 4
            r = (95 if d % 2 == 0 else 55) * (0.5 + 0.6 * k)
            line(add, (x - r * math.cos(ang), 520 - r * math.sin(ang)), (x + r * math.cos(ang), 520 + r * math.sin(ang)),
                 (0.5 * a, 0.48 * a, 0.4 * a), 4)
    # kính nhỏ dưới đất
    line(img, (XS - 45, YT + 10), (XS + 5, YT - 50), (0.85, 0.87, 0.92), 34, a)
    line(img, (XS - 18, YT - 18), (XS - 50, YT + 60), (0.6, 0.62, 0.68), 8, a)
    line(img, (XS - 18, YT - 18), (XS + 18, YT + 60), (0.6, 0.62, 0.68), 8, a)


def _sang_cap(t, T0, P):
    """Độ sáng tương đối của cặp sao: hai lần che trong một vòng, một lần sâu một lần nông."""
    x = ((t - T0) / P) % 1.0
    def hut(c):
        d = min(abs(x - c), 1 - abs(x - c)) * P
        return 1 - smooth((d - 0.10) / 0.16)
    return 1.0 - 0.50 * hut(0.0) - 0.26 * hut(0.5)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Đo khoảng cách [khó] ở chỗ này:",
    "một ngôi sao trông mờ có thể vì nó [yếu],",
    "cũng có thể vì nó ở [rất xa].",
    "Giống một [bóng đèn] trong đêm,",
    "xa [gấp đôi] thì trông",
    "chỉ còn sáng bằng [một phần tư].",
    "Muốn biết nó [xa bao nhiêu],",
    "phải biết nó [sáng thật] cỡ nào.",
])


@G.lru_cache(maxsize=None)
def bong_den():
    tron = [(0.47 * math.sin(q), 0.15 + 0.47 * math.cos(q)) for q in np.linspace(0, 2.05, 22)]
    (r0, y0), n = tron[-1], 12                     # cổ bóng thon dần, nối trơn vào bầu tròn
    co = [(0.19 + (r0 - 0.19) * (1 - smooth(i / n)), y0 + (-0.46 - y0) * i / n) for i in range(1, n + 1)]
    kinh = G.lathe(tron + co, 64)
    dui = G.lathe([(0.19, -0.46), (0.20, -0.52), (0.18, -0.58), (0.20, -0.64), (0.18, -0.70), (0.20, -0.76), (0.10, -0.86),
                   (0.0, -0.88)], 32)
    return kinh, dui
