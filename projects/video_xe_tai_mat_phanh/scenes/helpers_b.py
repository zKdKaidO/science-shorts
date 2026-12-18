"""Khung 5–7: những cách tiết kiệm nguy hiểm · đường cứu nạn · người đi đường nên làm gì."""

import math

import numpy as np

from core.engine import RECT
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk
from geometry.hinh_hoc import arrow3d
from .helpers_a import hien, t, cam_theo_xe

N_TQ = "Ảnh minh hoạ: đường cứu nạn trên cao tốc G95, Trung Quốc\nN509FZ, CC BY-SA 4.0, Wikimedia Commons"
N_DUC = "Ảnh minh hoạ: làn cứu nạn phủ sỏi, cao tốc A7, Đức\nPresse03, CC BY-SA 3.0, Wikimedia Commons"
N_NZ = "Ảnh minh hoạ: đường cứu nạn dốc ngược, New Zealand\nIngolfson, phạm vi công cộng, Wikimedia Commons"


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Có những thói quen",
    "làm phanh [nóng nhanh hơn] nhiều:",
    "[chở quá tải],",
    "vì năng lượng [tăng theo khối lượng];",
    "[thả trôi về số 0]",
    "cho đỡ tốn dầu,",
    "khiến xe [mất hẳn lực ghìm] của động cơ;",
    "và [chậm bảo dưỡng],",
    "[má phanh mòn],",
    "hệ thống hơi [rò rỉ].",
])


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Khi phanh đã mất,",
    "nhiều con đèo trên thế giới",
    "có [đường cứu nạn]:",
    "một làn đường cụt",
    "phủ [sỏi tròn rất dày],",
    "hoặc [dốc ngược lên núi].",
    "Bánh xe [lún vào sỏi],",
    "mỗi viên sỏi lăn đi",
    "[lấy mất một ít năng lượng],",
    "và cả chiếc xe nặng hàng chục tấn",
    "dừng lại chỉ sau [vài trăm mét].",
])


def vi_tri_xe(u, t0, t1):
    k = seg(u, t0, t1)
    return -14.0 + 38.0 * (2 * k - k * k), 38.0 * (2 - 2 * k) / max(1e-3, t1 - t0)


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Nếu bạn đi xe máy hay ô tô qua đèo,",
    "[đừng bám sát] phía sau",
    "hay ngay phía trước [xe tải, xe khách]",
    "lúc đổ dốc,",
    "[đừng vượt] ở khúc cua,",
    "và [nhường đường]",
    "khi nghe [còi dồn dập].",
    "Còn với tài xế:",
    "về [số thấp] từ đỉnh đèo,",
    "để [động cơ gánh bớt] cho phanh.",
])


def ve_xe_may(m, X, a=1.0):
    for x in (-0.45, 0.45):
        m.draw(G.cylinder_mesh(0.3, 0.1, 24), xform=X @ T((x, 0.3, 0)) @ Rx(math.pi / 2), color=G.C_TYRE, alpha=a)
    m.draw(G.box_mesh((0.9, 0.3, 0.3), bevel=0.1), xform=X @ T((0, 0.6, 0)), color=(0.8, 0.15, 0.15), alpha=a)
    m.draw(G.sphere_mesh(0.16, 16), xform=X @ T((-0.05, 1.15, 0)), color=(0.95, 0.85, 0.2), alpha=a)
    m.draw(G.box_mesh((0.3, 0.45, 0.32), bevel=0.1), xform=X @ T((-0.05, 0.88, 0)), color=(0.2, 0.3, 0.5), alpha=a)
