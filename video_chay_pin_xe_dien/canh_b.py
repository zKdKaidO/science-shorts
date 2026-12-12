"""Khung 5–7: vì sao chết người · những thói quen nguy hiểm · sạc sao cho an toàn."""

import math

import numpy as np

from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk
from canh_a import hien, t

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


def khung5(img, add, u, D):
    t1, t2, t3, t4, t5, t6, t7 = (t(PD5, i) for i in range(1, 8))
    ap = 1 - smooth(seg(u, t2 - 0.2, t2 + 0.4))
    if ap > 0.01:
        cam = cam_path(u, [(0.0, lk((7.0, 7.0, 11.0), (0, 0.3, 0), 38)), (t2, lk((5.0, 5.5, 9.0), (0, 0.3, 0), 38))])
        m, s3 = G.scene(cam, 10, 80)
        # dập bằng nước: lửa nhỏ dần, rồi bùng lại
        lua_k = 1.0 - 0.85 * smooth(seg(u, 0.4, t1 - 0.2)) + 0.85 * smooth(seg(u, t1 + 0.2, t1 + 0.7))
        G.ve_khoi_pin(m, s3, add, a=ap, heat=lambda i, j: 0.55 + 0.45 * lua_k)
        for k, (i, j) in enumerate([(1, 1), (3, 2), (4, 0)]):
            x, _, z = G.pack_pos(i, j)
            G.lua(s3, add, (x, G.CELL_H / 2 + 0.3, z), u + k * 0.31, a=ap * lua_k, size=1.4, n=26, seed=k * 3)
        if u < t1 + 0.3:
            for i in range(30):
                ph = (u * 1.5 + G.hsh(i, 51)) % 1.0
                q = (-2 + 4 * G.hsh(i, 52) - 1.5 * ph, 7.0 - 6.0 * ph, -1 + 2 * G.hsh(i, 53))
                s3.sphere(q, 0.1, (0.45, 0.7, 1.2), a=ap * hien(u, 0.3, t1 + 0.3, 0.3) * 0.8)
        G.flush(img, m, s3)
    ah = 1 - ap
    if ah > 0.01:
        cam = cam_path(u, [(t2 - 0.3, lk((-4.2, 2.2, 5.2), (-1.6, 0.7, -1.2), 42)),
                           (t4, lk((-4.6, 2.0, 5.6), (-2.2, 0.9, -1.2), 42)),
                           (t5, lk((-5.5, 5.5, 13.5), (0.0, 4.0, -1.0), 40)),
                           (D, lk((-3.5, 6.0, 14.5), (0.3, 4.4, -1.0), 40))])
        m, s3 = G.scene(cam, 10, 90)
        lv = smooth(seg(u, t6 - 0.6, D + 0.5))
        dem = smooth(seg(u, t5, t5 + 0.8))
        toi = (min(1.0, 0.45 * dem + 0.6 * smooth(seg(lv, 0.0, 0.4))), min(1.0, 0.45 * dem + 0.6 * smooth(seg(lv, 0.3, 0.7))),
               min(1.0, 0.45 * dem + 0.6 * smooth(seg(lv, 0.55, 0.95))))
        chay = smooth(seg(u, t5 + 0.6, t6))
        ve_tang_tret(m, s3, add, u, a=ah, toi=toi, led=1.0 - chay, burn=0.6 * chay)
        G.lua(s3, add, PIN_W, u, a=ah * chay, size=1.0, n=36)
        G.khoi_nha(s3, u, lv, a=ah)
        G.flush(img, m, s3)
        G.nhan(img, cam, (G.XE_O[0], 1.3, G.XE_O[2]), "xe đang sạc", u, t2 + 0.2, t4, dy=-60, size=42)
        G.nhan(img, cam, (G.HX0, 1.3, -1.1), "[cửa ra duy nhất]", u, t4, t5 + 0.6, dx=60, dy=-120, size=44)
        if u > t7 - 0.2:
            x, y, z = cam.p((1.65, G.FH * 0.6, G.STAIR_Z))
            if z > 0:
                G.dau_x(img, x, y, 55, a=ah * hien(u, t7 - 0.1, None, 0.25))
    G.chu_tren(img, "[khó dập], dễ bùng lại", u, 0.2, t2, y=380, size=78, width=1000)
    G.chu_tren(img, "xe chặn [lối ra duy nhất]", u, t(PD5, 4), t6, y=380, size=74, width=1000)
    G.chu_tren(img, "khói [lên cầu thang]", u, t6, None, y=380, size=80, width=1000)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, t1 + 0.25, 5.0)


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


def khung6(img, add, u, D):
    t1, t2, t4, t6, t7 = t(PD6, 1), t(PD6, 2), t(PD6, 4), t(PD6, 6), t(PD6, 7)
    a_anh = hien(u, t6 - 0.1, t7 + 0.15, 0.3)
    a3 = 1 - smooth(seg(u, t6 - 0.1, t6 + 0.2)) + smooth(seg(u, t7 - 0.15, t7 + 0.15))
    a3 = min(1.0, a3)
    if a3 > 0.01:
        cam = cam_path(u, [(0.0, lk((-3.6, 2.4, 4.6), (-1.5, 0.7, -1.3), 42)),
                           (t2, lk((-2.6, 1.6, 3.4), (-0.8, 0.4, -1.2), 42)),
                           (t4, lk((-3.8, 2.2, 3.8), (-1.7, 0.4, -1.2), 42)),
                           (t6, lk((-3.8, 2.2, 3.8), (-1.7, 0.4, -1.2), 42)),
                           (t7, lk((-5.0, 2.6, 5.8), (-2.0, 1.0, -1.0), 42)),
                           (D, lk((-5.4, 2.8, 6.4), (-2.1, 1.0, -1.0), 42))])
        m, s3 = G.scene(cam, 10, 60)
        dem = hien(u, t1 - 0.2, t2, 0.3)
        ve_tang_tret(m, s3, add, u, a=a3, toi=(0.55 * dem, 0.5, 0.5), led=1.0, sac_do=hien(u, t2, t4, 0.3),
                     ngap=hien(u, t4, t6, 0.4))
        G.flush(img, m, s3)
        # dấu X đỏ chỗ từng ý
        diem = [(t1, t2, (G.XE_O[0], 1.2, G.XE_O[2])), (t2 + 0.3, t4, SAC), (t4 + 0.3, t6, (G.XE_O[0], 0.4, G.XE_O[2])),
                (t7 + 0.3, None, (G.HX0, 1.1, -1.1))]
        for t0_, t1_, p in diem:
            x, y, z = cam.p(p)
            if z > 0 and u >= t0_:
                G.dau_x(img, x, y, 50, a=a3 * hien(u, t0_, t1_, 0.2))
    if a_anh > 0.01:
        G.anh(img, "pin_hong.jpg", u, t6 - 0.1, t7 + 0.15, cx=0.5, cy=0.5, z=(0.95, 1.05), f=0.3)
        G.toi_duoi(img, a_anh)
        G.nguon(img, N_PIN_HONG, a_anh)
    G.chu_tren(img, "[nguy cơ tăng lên]", u, 0.2, t1, y=380, size=80, width=1000)
    items = ["[1] sạc rồi [đi ngủ]", "[2] sạc [không đúng loại]", "[3] xe [từng ngập, va đập]",
             "[4] [độ pin] trôi nổi", "[5] xe [chắn lối thoát]"]
    for k, (a_, b_) in enumerate([(t1, t2), (t2, t4), (t4, t6), (t6, t7), (t7, None)]):
        G.chu_tren(img, items[k], u, a_, b_, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD6)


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


def khung7(img, add, u, D):
    t1, t2, t4, t6, t8, t9, t10, t12 = (t(PD7, i) for i in (1, 2, 4, 6, 8, 9, 10, 12))
    a_cell = hien(u, t10 - 0.1, t12 + 0.1, 0.3)
    a3 = 1 - a_cell if u < t12 else smooth(seg(u, t12 - 0.1, t12 + 0.3))
    if a3 > 0.01:
        cam = cam_path(u, [(0.0, lk((O_HG[0] - 0.6, 0.9, O_HG[2] + 2.2), O_HG, 38)),
                           (t2 + 1.0, lk((O_HG[0] - 1.0, 1.0, O_HG[2] + 2.6), O_HG, 38)),
                           (t4 - 0.7, lk((O_HG[0] - 1.1, 1.05, O_HG[2] + 2.7), O_HG, 38)),
                           (t4, lk((-3.6, 1.0, 3.6), (DAU_BAO[0], 2.0, DAU_BAO[2]), 42)),
                           (t8, lk((-3.6, 1.0, 3.6), (DAU_BAO[0], 2.0, DAU_BAO[2]), 42)),
                           (t9 + 0.5, lk((-5.0, 5.0, 13.0), (0.0, 4.0, -1.0), 40)),
                           (D, lk((-4.4, 5.4, 13.6), (0.2, 4.2, -1.0), 40))])
        m, s3 = G.scene(cam, 10, 90)
        # sau t8: xe dời ra xa cửa (vào sâu trong nhà, cạnh tường sau)
        dch = smooth(seg(u, t8 + 0.4, t9 + 0.6))
        ve_tang_tret(m, s3, add, u, a=a3, toi=(0.0, 0.0, 0.0), led=1.0 - smooth(seg(u, t2, t2 + 0.3)), xe_dx=1.4 * dch)
        quay = 0.35 * smooth(seg(u, 0.3, t2)) if u < t2 + 0.3 else 0.35
        G.ve_o_hen_gio(m, s3, add, T(O_HG), u, a=a3, quay=quay, tat=smooth(seg(u, t2, t2 + 0.3)))
        alarm = hien(u, t(PD7, 6), t8, 0.2)
        G.ve_dau_bao(m, s3, add, T(DAU_BAO), u, a=a3, alarm=alarm)
        if hien(u, t(PD7, 6), t8) > 0.01:
            for i in range(14):
                ph = (u * 0.5 + G.hsh(i, 61)) % 1.0
                s3.sphere((DAU_BAO[0] + 0.8 * (G.hsh(i, 62) - 0.5), 1.4 + 1.2 * ph, DAU_BAO[2] + 0.6 * (G.hsh(i, 63) - 0.5)),
                          0.18, G.C_SMOKE, a=a3 * 0.25 * (1 - ph) * alarm)
        G.flush(img, m, s3)
        if u > t(PD7, 6):
            x, y, z = cam.p(DAU_BAO)
            if z > 0:
                G.song_coi(img, x, y, u, t(PD7, 6), a=a3 * alarm, r1=420)
        if t9 - 0.1 < u < t10:
            x, y, z = cam.p((G.HX0, 1.1, -1.1))
            if z > 0:
                G.nhan(img, cam, (G.HX0, 1.6, -1.1), "[lối thoát thông]", u, t9 + 0.4, t10, dy=-80, size=44)
    if a_cell > 0.01:
        G.anh(img, "pin_hong.jpg", u, t10 - 0.1, t12 + 0.1, cx=0.5, cy=0.5, z=(1.1, 0.98), f=0.3)
        G.toi_duoi(img, a_cell)
        G.nguon(img, N_PIN_HONG, a_cell)
    G.chu_tren(img, "ổ cắm hẹn giờ ≈ [100.000 đ]", u, t1, t4, y=380, size=62, width=1040)
    G.chu_tren(img, "đầu báo khói ≈", u, t4, t8, y=350, size=62, width=1040)
    G.chu_tren(img, "[300.000–450.000 đ]", u, t4, t8, y=440, size=72, width=1040)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t1 + 0.3, t4, y=470, size=34, width=900)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t4, t8, y=530, size=34, width=900)
    G.chu_tren(img, "sạc khi [có người thức]", u, t8, t10, y=380, size=76, width=1000)
    G.chu_tren(img, "pin [phồng, nóng, mùi lạ]:", u, t10, t12, y=380, size=62, width=1000)
    G.chu_tren(img, "[ngừng sạc]", u, t(PD7, 11), t12, y=490, size=76, width=1000)
    G.chu_tren(img, "thoát ra, gọi [114]", u, t12, None, y=380, size=96, width=1000)
    G.phu_de_khung(img, u, PD7)
