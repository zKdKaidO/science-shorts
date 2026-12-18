"""Khung 1–4: móc 34 °C giữa đông · giằng co hai khối khí · khí chìm xuống bị nén nóng lên · trời quang, đêm vẫn ấm.
khungN(img, add, u, D): u = giây hoạt hình gốc (nhịp đọc 3,5 tiếng/giây, xem script.txt)."""

import math

import numpy as np

from core.engine import add_glow, circle
from core.hoat_hinh import in_out_cubic, in_out_sine, out_back, out_cubic
from core.design_tokens import CX, ZONE_LOW, ZONE_TOP
from core.khong_gian import cam_path, look_at
from core.the_chu import chip, formula_card, note, pop_in, ribbon, wipe, zigzag
from core.typography import count
from audio.am_thanh import impact_shake
from geometry.hinh_hoc import arrow3d, box_mesh
from .. import visuals as G
from ..visuals import T, S, seg

TOP = ZONE_TOP + 30
LOW = ZONE_LOW - 30


def lk(eye, tgt, fov=38):
    return look_at(np.asarray(eye, float), np.asarray(tgt, float), fov)


# =====================================================================  KHUNG 1 — 34 °C giữa tháng 12
TH1 = (-1.35, 0.25, 1.75)


# =====================================================================  KHUNG 2 — giằng co hai khối khí


# =====================================================================  KHUNG 3 — khí chìm xuống bị nén, nóng lên
KM = 1.1                                      # đơn vị cảnh mỗi km


# =====================================================================  KHUNG 4 — trời quang, đêm vẫn ấm
