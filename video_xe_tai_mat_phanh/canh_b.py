"""Khung 5–7: những cách tiết kiệm nguy hiểm · đường cứu nạn · người đi đường nên làm gì."""

import math

import numpy as np

from core.engine import RECT
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk
from thu_vien_3d.hinh_hoc import arrow3d
from canh_a import hien, t, cam_theo_xe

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


def khung5(img, add, u, D):
    t1, t2, t4, t6, t7 = t(PD5, 1), t(PD5, 2), t(PD5, 4), t(PD5, 6), t(PD5, 7)
    ad = 1 - smooth(seg(u, t7 - 0.3, t7 + 0.3))
    if ad > 0.01:
        s = 0.2 + 0.25 * seg(u, 0, t7)
        cam = cam_theo_xe(s, xa=1.1, cao=1.1, ben=-1.0)
        m, s3 = G.scene(cam, 20, 120)
        G.ve_deo(m, s3, add, u, a=ad)
        X = G.dat_xe(s, k=0.38)
        qt = hien(u, t2 - 0.2, t4 + 0.2, 0.4)
        G.ve_xe_tai(m, s3, add, X, u, a=ad, qua_tai=qt, hot=0.3 * qt, spin=-u * 5)
        k_ghim = (1 - smooth(seg(u, t(PD5, 5), t6))) * hien(u, t4, t7, 0.3)
        if k_ghim > 0.01:
            p0 = G.apply(X, (2.4, 1.2, 0))
            p1 = G.apply(X, (2.4 - 3.0, 1.2, 0))
            m.draw(arrow3d(tuple(p0), tuple(p1), r_shaft=0.08, head_len=0.35, head_r=0.2), color=G.C_E, glow=0.8,
                   alpha=ad * k_ghim)
        G.flush(img, m, s3)
        if t2 - 0.2 < u < t4 + 0.2:
            v = 0.55 + 0.35 * smooth(seg(u, t(PD5, 3), t(PD5, 3) + 1.0))
            G.thanh_nang_luong(img, 110, 1110, 700, v, a=ad * qt)
            G.chu_xy(img, "năng lượng", 150, 1180, u, t2, t4 + 0.2, size=38, width=400)
        if t4 < u < t7:
            G.chu_xy(img, "[N]", 920, 760, u, t4 + 0.2, t7, size=150, width=300)
            G.dau_x(img, 920, 760, 80, a=ad * hien(u, t6, t7, 0.25))
    at = 1 - ad
    if at > 0.01:
        cam = cam_path(u, [(t7 - 0.3, lk((0.8, 0.5, 7.2), (0, 0, 0), 40)), (D, lk((-0.6, 0.3, 6.4), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_tang_trong(m, s3, add, T((0, 0, 0)), u, a=at, heat=0.3, mon=smooth(seg(u, t(PD5, 8), t(PD5, 8) + 0.8)),
                        spin=-u * 2)
        G.flush(img, m, s3)
        if u > t(PD5, 9) - 0.1:
            a = at * hien(u, t(PD5, 9) - 0.1, None)
            for i in range(16):
                ph = (u * 1.8 + G.hsh(i, 12)) % 1.0
                img.put(RECT, 760 + 260 * ph, 1060 - 120 * ph * (G.hsh(i, 13) - 0.3), 12 - 7 * ph, 12 - 7 * ph,
                        (0.92, 0.96, 1.0), 0.7 * (1 - ph) * a)
            G.chu_xy(img, "xì hơi", 870, 1150, u, t(PD5, 9), None, size=40, width=300)
    G.chu_tren(img, "phanh [nóng nhanh hơn]", u, 0.2, t2, y=380, size=70, width=1040)
    G.chu_tren(img, "[1] [chở quá tải]", u, t2, t4, y=380, size=84, width=1040)
    G.chu_tren(img, "[2] [thả trôi] số 0", u, t4, t7, y=380, size=84, width=1040)
    G.chu_tren(img, "[3] má phanh mòn, [rò hơi]", u, t7, None, y=380, size=62, width=1040)
    G.phu_de_khung(img, u, PD5)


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


def khung6(img, add, u, D):
    t2, t3, t5, t6 = t(PD6, 2), t(PD6, 3), t(PD6, 5), t(PD6, 6)
    a0 = G.anh(img, "ramp_tq.jpg", u, -0.4, t3 + 0.3, cx=0.55, cy=0.5, z=(0.96, 1.08))
    a1 = G.anh(img, "ramp_soi_duc.jpg", u, t3, t5 + 0.3, cx=0.4, cy=0.55, z=(1.08, 0.97))
    a2 = G.anh(img, "ramp_nz.jpg", u, t5, t6 + 0.3, cx=0.5, cy=0.5, z=(0.96, 1.07))
    if max(a0, a1, a2) > 0.01:
        G.toi_duoi(img, max(a0, a1, a2))
    for a, n in [(a0, N_TQ), (a1, N_DUC), (a2, N_NZ)]:
        G.nguon(img, n, a)
    if u > t6 - 0.2:
        a = smooth(seg(u, t6 - 0.2, t6 + 0.3))
        x, v = vi_tri_xe(u, t6 - 0.3, D - 0.6)
        cam = lk((x - 6.5, 3.6, 8.0), (x + 0.6, 0.8, 0.0), 40)
        m, s3 = G.scene(cam, 20, 90)
        m.draw(G.box_mesh((34.0, 0.3, 3.6)), xform=T((15.0, 0.0, 0)), color=G.C_GRAVEL, alpha=a)
        m.draw(G.box_mesh((30.0, 0.1, 3.6)), xform=T((-15.0, -0.05, 0)), color=G.C_ROAD, alpha=a)
        m.draw(G.box_mesh((80.0, 0.08, 50.0)), xform=T((0, -0.2, 0)), color=G.C_GRASS, alpha=a)
        for z in (-1.95, 1.95):
            for k in range(18):
                m.draw(G.box_mesh((0.12, 0.6, 0.12)), xform=T((-2 + 2 * k, 0.3, z)), color=(0.9, 0.9, 0.9), alpha=a)
        lun = 0.16 * smooth(seg(x, -0.5, 1.5))
        X = T((x, -lun, 0)) @ S(0.75)
        G.ve_xe_tai(m, s3, add, X, u, a=a, hot=0.6, spin=-x * 2.4)
        for i in range(320):
            gx, gy, gz = G.soi_vi_tri(i)
            q = [gx, gy + 0.12, gz]
            for wx, _, wz in G.TRUCK_WHEELS[::2]:
                d = (x + wx * 0.75) - gx
                if 0 < d < 1.6 and abs(gz - wz * 0.75) < 0.6 and x > 0:
                    f = d / 1.6
                    q[1] += 0.9 * math.sin(math.pi * f) * min(1.0, v / 6)
                    q[2] += (0.6 if gz > wz * 0.75 else -0.6) * f * min(1.0, v / 6)
            s3.sphere(tuple(q), 0.1, G.mix(G.C_GRAVEL, (0.6, 0.55, 0.45), G.hsh(i, 84)), a=a)
        G.flush(img, m, s3)
        nl = 1 - smooth(seg(x, 0.0, 24.0))
        G.thanh_nang_luong(img, 110, 1110, 700, nl, a=a)
        G.chu_xy(img, "năng lượng", 150, 1180, u, t6, None, size=38, width=400)
        if u > t(PD6, 10) - 0.2:
            G.chu_tren(img, "dừng sau [vài trăm mét]", u, t(PD6, 10), None, y=490, size=60, width=1040)
    G.chu_tren(img, "[đường cứu nạn]", u, 0.2, t3, y=380, size=96, width=1040)
    G.chu_tren(img, "làn cụt phủ [sỏi tròn]", u, t3, t5, y=380, size=80, width=1040)
    G.chu_tren(img, "hoặc [dốc ngược]", u, t5, t6, y=380, size=84, width=1040)
    G.chu_tren(img, "sỏi [lấy đi năng lượng]", u, t6, None, y=380, size=78, width=1040)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t6 - 0.3 + 0.205 * (D - 0.3 - t6), 3.0)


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


def khung7(img, add, u, D):
    t1, t4, t5, t7, t8 = t(PD7, 1), t(PD7, 4), t(PD7, 5), t(PD7, 7), t(PD7, 8)
    s = 0.32 + 0.3 * seg(u, 0, D)
    cam = cam_path(u, [(0.0, cam_theo_xe(s, xa=2.4, cao=4.0, ben=0.3)),
                       (t7, cam_theo_xe(0.32 + 0.3 * t7 / D, xa=2.6, cao=4.6, ben=0.5)),
                       (D, cam_theo_xe(0.62, xa=1.2, cao=1.3, ben=1.0))])
    m, s3 = G.scene(cam, 20, 120)
    G.ve_deo(m, s3, add, u)
    X = G.dat_xe(s, k=0.38)
    G.ve_xe_tai(m, s3, add, X, u, spin=-u * 4)
    # xe máy: lúc đầu bám sát sau xe tải, rồi lùi xa
    lui = smooth(seg(u, t1 + 0.5, t1 + 2.0))
    s_m = s - 0.04 - 0.08 * lui
    Xm = G.dat_xe(s_m, k=0.3) @ T((0, 0, 1.0 * lui))
    ve_xe_may(m, Xm, 1.0)
    # vùng nguy hiểm trước và sau xe tải
    az = hien(u, t1, t4 + 0.3)
    if az > 0.01:
        for ds in (-0.05, 0.065):
            p = G.duong(s + ds) + (0, 0.1, 0)
            d = G.huong(s + ds)
            m.draw(G.box_mesh((2.0, 0.05, 1.7)), xform=T(tuple(p)) @ Ry(math.atan2(-d[2], d[0])),
                   color=(1.4, 0.15, 0.1), glow=0.6, alpha=0.4 * az)
    if u > t7:
        k = hien(u, t8, None, 0.4)
        p0 = G.apply(X, (2.4, 1.2, 0))
        p1 = G.apply(X, (2.4 - 3.2, 1.2, 0))
        m.draw(arrow3d(tuple(p0), tuple(p1), r_shaft=0.08, head_len=0.35, head_r=0.2), color=G.C_E, glow=0.8, alpha=k)
    G.flush(img, m, s3)
    if t5 - 0.1 < u < t7:
        x, y, z = cam.p(tuple(G.apply(X, (2.0, 2.4, 0))))
        if z > 0:
            G.song_coi(img, x, y, u, t5, a=hien(u, t5, t7, 0.3), r0=40, r1=260, color=(1.0, 0.8, 0.3))
    if az > 0.01:
        G.nhan(img, cam, tuple(G.duong(s - 0.05) + (0, 0.6, 0)), "[đừng ở đây]", u, t1 + 0.2, t4, dy=-40, size=42)
    G.chu_tren(img, "đừng bám [sát xe lớn]", u, t1, t4, y=380, size=80, width=1040)
    G.chu_tren(img, "[không vượt] ở khúc cua", u, t4, t5, y=380, size=66, width=1040)
    G.chu_tren(img, "nghe còi: [nhường đường]", u, t5, t7, y=380, size=68, width=1040)
    G.chu_tren(img, "số thấp:", u, t7, None, y=350, size=72, width=1040)
    G.chu_tren(img, "[động cơ gánh bớt]", u, t7 + 0.3, None, y=450, size=84, width=1040)
    G.phu_de_khung(img, u, PD7)
