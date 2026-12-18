"""Khung 1–3: tiền cho mái nhà · mọi nhà máy đều quay một máy phát · điện Việt Nam từ đâu.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem script.txt)."""

import math

import numpy as np

from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.hoat_hinh import in_out_cubic, in_quad, out_back, out_cubic
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, pop_in, ribbon, wipe
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import box_mesh, cylinder_mesh, sphere_mesh, tube_along
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


def sky_and_ground(m, kn=0.0, gw=16.0):
    sky = G.mix((0.30, 0.55, 0.95), (0.03, 0.04, 0.11), kn)
    m.draw(box_mesh((24.0, 14.0, 0.1), 0.0), xform=T((0, 5.0, -7.0)), color=tuple(sky), glow=0.9 - 0.75 * kn)
    m.draw(box_mesh((gw, 0.1, 12.0), 0.0), xform=T((0, -0.05, -1.0)),
           color=tuple(G.mix(G.C_GRASS, (0.08, 0.10, 0.09), kn)), metal=0.05)


# =====================================================================  KHUNG 1 — tiền cho mái nhà
ORDER = (2, 1, 3, 0, 4)


# =====================================================================  KHUNG 2 — mọi nhà máy đều quay
TUR_X = -2.7
WIRE = np.array([(0.0, 1.17, 0.0), (0.0, 1.65, 0.0), (0.0, 1.65, -1.6), (0.0, 1.25, -1.6)])


def rotor_angle(u):
    t = max(0.0, u - 1.0)
    return 2.6 * (t - 0.8 * (1 - math.exp(-t / 0.8)))          # tăng tốc êm từ 0


# =====================================================================  KHUNG 3 — điện Việt Nam từ đâu
BARS = (  # %, nhãn, màu khối, màu chữ, thời điểm
    (46.2, "COAL 46%", G.C_COAL, G.T_COAL, 3.0),
    (32.6, "HYDRO 33%", G.C_HYDRO, G.T_HYDRO, 6.0),
    (12.1, "SOLAR, WIND & OTHER RENEWABLES 12%", G.C_SUN, G.T_SUN, 8.4),
    (6.2, "GAS 6%", G.C_GAS, G.T_GAS, 12.0),
    (2.7, "IMPORTS 3%", G.C_IMPORT, G.T_IMPORT, 14.0),
)
NUC_T = 16.6
BX0, LK, ROW0, ROWD, BT = -1.15, 0.05, 3.3, 0.72, 0.34


def row_y(k):
    return ROW0 - ROWD * k
