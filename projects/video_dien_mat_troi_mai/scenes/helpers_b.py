"""Khung 4–6: pin mặt trời không quay · nóng hơn, ít nước hơn · trữ nắng trưa cho buổi tối.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem script.txt)."""

import math

import numpy as np

from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.engine import add_glow, blit, circle, line, panel, planet, polyline, text_line
from core.hoat_hinh import in_out_cubic, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, pop_in, ribbon, wipe
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh, tube_along
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


# =====================================================================  KHUNG 4 — pin mặt trời không quay
N_TOP, JUNC, P_BOT = 0.62, 0.10, -0.95
DC_PATH = np.array([(1.55, N_TOP, 0.0), (1.95, N_TOP, 0.0), (1.95, 1.5, 0.0), (2.85, 1.5, 0.0)])
AC_PATH = np.array([(3.75, 1.5, 0.0), (5.2, 1.5, 0.0), (5.2, 1.3, 0.0)])
RET_PATH = np.array([(5.2, 0.82, 0.0), (5.2, P_BOT, 0.0), (1.6, P_BOT, 0.0)])
LAMP = np.array([5.2, 1.06, 0.0])
INV = np.array([3.3, 1.5, 0.0])
PERIOD = 1.6


def photon_events(u):
    """(x, z, thời điểm hấp thụ, độ sâu) của các photon đã rơi — hàm thuần theo u."""
    out = []
    if u < 3.4:
        return out
    for i in range(6):
        base = 3.4 + 0.27 * i
        n_max = int((u - base) / PERIOD) + 1
        for n in range(max(0, n_max - 2), n_max + 1):
            t0 = base + n * PERIOD
            if t0 > u + 0.6:
                continue
            k = i * 31 + n
            out.append((-1.3 + 2.6 * G.hsh(k, 41), -0.35 + 0.7 * G.hsh(k, 42), t0 + 0.6,
                        JUNC + 0.25 * (G.hsh(k, 43) - 0.5)))
    return out


# =====================================================================  KHUNG 5 — nóng hơn, ít nước hơn
FULL, DEAD = 1.5, 0.55
TOWN_X = 6.6


def water_level(u):
    return FULL - (FULL - DEAD) * in_out_cubic(seg(u, 7.0, 14.3))


def turb_angle(u):
    if u < 9.5:
        return 3.0 * u
    t = min(u, 14.5) - 9.5
    return 3.0 * 9.5 + 3.0 * t - 0.3 * t * t


# =====================================================================  KHUNG 6 — trữ nắng trưa cho buổi tối
def hour(u):
    if u < 5.1:
        return 7 + 5 * in_out_cubic(seg(u, 0.3, 5.1))
    if u < 9.7:
        return 12 + 2 * seg(u, 5.1, 9.7)
    if u < 14.6:
        return 14 + 7 * in_out_cubic(seg(u, 9.7, 14.6))
    return 21 + 1.0 * seg(u, 14.6, 19.6)


def demand(h):
    return 0.42 + 0.22 * math.exp(-((h - 14) / 3.2) ** 2) + 0.40 * math.exp(-((h - 21) / 1.7) ** 2) \
        - 0.12 * math.exp(-((h - 4) / 3) ** 2)


def solar(h):
    return 0.62 * max(0.0, math.sin(math.pi * (h - 6) / 12)) ** 1.4 if 6 < h < 18 else 0.0


CH_X0, CH_X1, CH_Y0, CH_Y1 = 140, 940, 470, 820            # khung đồ thị (pixel)


def chx(h):
    return CH_X0 + (CH_X1 - CH_X0) * h / 24.0


def chy(v):
    return CH_Y1 - (CH_Y1 - CH_Y0) * v / 1.1


BAT_X = T((1.15, 0.0, 0.75))
HOUSE_I = 2
