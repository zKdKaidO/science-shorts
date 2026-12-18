"""Khung 5–7: vì sao chết người · những thói quen nguy hiểm · sạc sao cho an toàn."""

import math

import numpy as np

from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk
from .helpers_a import hien, t

N_PIN_HONG = "Ảnh minh hoạ: pin 18650 hỏng sau 5 năm dùng\nRetired electrician, CC0, Wikimedia Commons"
N_CELL = "Ảnh minh hoạ: viên pin lithium-ion 18650 và 21700\nSevenethics, CC0, Wikimedia Commons"

XE_X = T(G.XE_O) @ Ry(math.pi)          # xe quay đầu về phía cửa cuốn (−x)
PIN_W = tuple(G.apply(XE_X, G.XE_PIN))
O_CAM = (G.HX1 - 1.2, 0.5, G.HZ0 + 0.08)     # ổ cắm trên tường sau tầng trệt
SAC = (G.XE_O[0] + 1.3, 0.08, G.XE_O[2] + 0.2)  # cục sạc trên sàn


def ve_tang_tret(m, s3, add, u, a=1.0, toi=(0, 0, 0), led=0.0, burn=0.0, sac_do=0.0, ngap=0.0, nguoi=1.0, xe_dx=0.0):
    G.ve_nha(m, s3, add, u, a=a, toi=toi, nguoi=nguoi)
    X = T((xe_dx, 0, 0)) @ XE_X
    pin = tuple(G.apply(X, G.XE_PIN))
    G.ve_xe(m, s3, add, X, u, a=a, burn=burn, led=led)
    # ổ cắm, dây sạc, cục sạc
    m.draw(G.box_mesh((0.16, 0.22, 0.05)), xform=T(O_CAM), color=(0.95, 0.95, 0.95), alpha=a)
    m.draw(G.box_mesh((0.3, 0.12, 0.18), bevel=0.03), xform=T(SAC),
           color=G.mix((0.12, 0.12, 0.13), (0.9, 0.15, 0.1), sac_do), glow=0.6 * sac_do, alpha=a)
    m.draw(G.tube_along((O_CAM, (O_CAM[0], 0.03, O_CAM[2] + 0.1), (SAC[0] + 0.15, 0.03, SAC[2])), r=0.015, n=8),
           color=(0.1, 0.1, 0.1), alpha=a)
    m.draw(G.tube_along(((SAC[0] - 0.15, 0.03, SAC[2]), (pin[0] + 0.2, 0.03, pin[2] + 0.2), pin), r=0.015, n=8),
           color=(0.1, 0.1, 0.1), alpha=a)
    if ngap > 0.01:
        m.draw(G.cylinder_mesh(1.3, 0.3 * ngap, 40), xform=T((G.XE_O[0], 0.15 * ngap, G.XE_O[2])),
               color=(0.35, 0.55, 0.75), alpha=0.55 * a, metal=0.3)


# =====================================================================  KHUNG 5
PD5 = G.cum(0.2, [
    "Đám cháy pin [rất khó dập],",
    "dập rồi vẫn có thể [bùng lại].",
    "Nguy hiểm hơn, xe thường được sạc",
    "ở [tầng trệt],",
    "ngay [lối ra duy nhất] của nhà ống,",
    "vào ban đêm khi mọi người [đang ngủ].",
    "[Khói độc] bốc lên cầu thang rất nhanh,",
    "chặn [đường thoát]",
    "của người ở tầng trên.",
])


# =====================================================================  KHUNG 6
PD6 = G.cum(0.2, [
    "Nhiều thói quen làm [nguy cơ tăng lên]:",
    "[cắm sạc rồi đi ngủ],",
    "dùng bộ sạc trôi nổi",
    "[không đúng loại],",
    "xe từng [ngập nước] hay [bị va đập]",
    "vẫn sạc tiếp,",
    "[độ thêm pin] không rõ nguồn gốc,",
    "và để xe [chắn ngay lối thoát hiểm].",
])


# =====================================================================  KHUNG 7
PD7 = G.cum(0.2, [
    "Một [ổ cắm hẹn giờ]",
    "giá khoảng [một trăm nghìn]",
    "sẽ [tự ngắt điện]",
    "sau số giờ bạn đặt.",
    "Một [đầu báo khói] giá vài trăm nghìn",
    "gắn trên trần chỗ để xe",
    "sẽ [đánh thức cả nhà]",
    "từ những giây đầu.",
    "Sạc khi [có người ở nhà],",
    "để xe [xa lối thoát].",
    "Nếu pin [phồng, nóng, có mùi lạ]:",
    "[ngừng sạc ngay].",
    "Khi cháy: [thoát ra trước],",
    "rồi gọi [114].",
])

DAU_BAO = (G.XE_O[0] + 0.3, G.FH - 0.25, G.XE_O[2] + 0.2)
O_HG = (O_CAM[0], O_CAM[1] + 0.02, O_CAM[2] + 0.12)
