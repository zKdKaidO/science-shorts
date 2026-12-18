"""Khung 5–7: khí lạnh luồn xuống như cái nêm (frông lạnh) · đổi cả khối khí sau một đêm · El Niño và rét 1/2016."""

import math

import numpy as np

from core.engine import add_glow, planet
from core.hoat_hinh import in_out_cubic, in_out_sine, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, pop_in, ribbon, wipe
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import arrow3d, box_mesh
from .. import visuals as G
from ..visuals import T, S, Ry, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


# =====================================================================  KHUNG 5 — nêm khí lạnh, frông lạnh
WL, WH = 4.0, 1.8


# =====================================================================  KHUNG 6 — đổi cả khối khí


# =====================================================================  KHUNG 7 — El Niño, nhưng đừng cất áo ấm
