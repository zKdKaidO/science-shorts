"""Khung 1–4: không bao giờ tỉnh dậy · lửa thiếu ô-xi · kẻ chiếm chỗ trong máu · vì sao người ngủ không tỉnh.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT
from core.hoat_hinh import out_back
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Ry, seg, smooth, lk

N_SUONG = "Ảnh minh hoạ: sương rét ở Hà Giang\nKhánh Hmoong, CC BY 2.0, Wikimedia Commons"
N_HN = "Ảnh minh hoạ: bán than tổ ong ở Hà Nội\nCEphoto, Uwe Aranas, CC BY-SA 3.0, Wikimedia Commons"
N_TTO = "Ảnh minh hoạ: than tổ ong đang nhóm\nDryPot, CC BY 2.5, Wikimedia Commons"
N_HONG = "Ảnh minh hoạ: than hồng\nMUuslimabonu, CC0, Wikimedia Commons"
N_BEP = "Ảnh minh hoạ: đun nấu bằng than, Myanmar\nSarKaLay, CC BY-SA 4.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Rét đang [quay lại].",
    "Mùa rét đầu năm nay,",
    "Trung tâm Chống độc [Bạch Mai]",
    "liên tục nhận ca [ngộ độc khí CO]",
    "vì [đốt than sưởi] trong phòng kín.",
    "Ở [Hà Tĩnh], ba người trong một gia đình,",
    "có cả [một em bé mới sinh],",
    "đã [không bao giờ tỉnh dậy].",
    "Vì sao [một chậu than]",
    "lại giết người [lặng lẽ] đến vậy?",
])


def khung1(img, add, u, D):
    """Toàn cảnh thật."""
    b = [-0.4, t(PD1, 1), t(PD1, 3), t(PD1, 5), t(PD1, 8), D + 0.5]
    a0 = G.anh(img, "suong_ha_giang.jpg", u, b[0], b[1] + 0.3, cx=0.5, cy=0.5, z=(1.08, 0.95), pan=(0, 40))
    a1 = G.anh(img, "than_to_ong_ha_noi.jpg", u, b[1], b[2] + 0.3, cx=0.45, cy=0.5, z=(0.95, 1.06), pan=(-40, 0))
    a2 = G.anh(img, "than_to_ong_moi.jpg", u, b[2], b[3] + 0.3, cx=0.5, cy=0.5, z=(0.96, 1.1))
    a3 = G.anh(img, "than_hong.jpg", u, b[3], b[4] + 0.3, cx=0.5, cy=0.5, z=(1.12, 0.96))
    a4 = G.anh(img, "bep_than.jpg", u, b[4], b[5], cx=0.5, cy=0.55, z=(0.95, 1.07), pan=(0, -50))
    for tb in b[1:5]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_SUONG), (a1, N_HN), (a2, N_TTO), (a3, N_HONG), (a4, N_BEP)]:
        G.nguon(img, n, a)
    G.chu_tren(img, "rét [giảm 10°C]", u, t(PD1, 0), t(PD1, 1), y=400)
    G.chu_tren(img, "ngộ độc [khí CO]", u, t(PD1, 2), t(PD1, 4), y=400)
    G.chu_tren(img, "đốt than [trong phòng kín]", u, t(PD1, 4), t(PD1, 5), y=400, size=74, width=1000)
    G.chu_tren(img, "Hà Tĩnh: [3 người]", u, t(PD1, 5), t(PD1, 8), y=380, size=86)
    G.chu_tren(img, "không tỉnh dậy", u, t(PD1, 5) + 0.4, t(PD1, 8), y=490, size=64)
    G.chu_tren(img, "[vì sao?]", u, t(PD1, 8), None, y=400, size=120)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 7), 5.0)


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Than cháy cần [ô-xi].",
    "Đủ ô-xi, nó tạo ra [khí CO2],",
    "tương đối [vô hại].",
    "Nhưng trong [phòng đóng kín],",
    "ô-xi [cạn dần],",
    "than [cháy không hết]",
    "và sinh ra [khí CO].",
    "Khí này [không màu, không mùi],",
    "không cay mắt.",
    "Bạn không thể biết",
    "nó đang [dày lên] quanh mình.",
])

EMB = [(math.cos(i * 2.39) * 0.75 * math.sqrt((i + .5) / 9), 0.0, math.sin(i * 2.39) * 0.75 * math.sqrt((i + .5) / 9))
       for i in range(9)]


def phan_ung(m, s3, add, u, a, o2_level, ra_co):
    """Cận cảnh mặt than: O₂ bay tới, gặp C → CO₂ (đủ ô-xi) hoặc CO (thiếu ô-xi) bay lên."""
    for i, p in enumerate(EMB):
        fl = 0.8 + 0.2 * math.sin(u * 3 + i)
        m.draw(G.sphere_mesh(0.36, 28), xform=T(p) @ S((1, 0.55, 1)), color=G.mix((0.12, 0.08, 0.07), (0.85, 0.28, 0.07), fl * 0.8),
               glow=0.3 * fl, alpha=a)
        G.phan_tu(s3, (p[0], 0.24, p[2]), "C", a=a, r=0.1)
    s3.glow(add, (0, 0.2, 0), 1.6 * a, (0.8, 0.3, 0.08))
    n = 10
    for i in range(n):
        P = 2.6
        ph = (u / P + i / n) % 1.0
        site = np.array(EMB[i % 9]) + (0, 0.3, 0)
        start = site + np.array([1.6 * math.cos(i * 1.9), 1.9, 1.2 * math.sin(i * 1.9)])
        has_o2 = (G.hsh(i, 7) < o2_level)
        if ph < 0.45:
            if has_o2:
                k = smooth(ph / 0.45)
                G.phan_tu(s3, start * (1 - k) + site * k, "O2", a=a, r=0.11, rot=i)
        elif has_o2:
            k = (ph - 0.45) / 0.55
            q = site + np.array([0.25 * math.sin(i), 2.2 * k, 0.25 * math.cos(i)])
            kind = "CO" if ra_co else "CO2"
            G.phan_tu(s3, q, kind, a=a * (1 - k * 0.6), r=0.11, rot=i + u)
            if ph < 0.52:
                s3.glow(add, tuple(site), 0.6 * a, (1.0, 0.8, 0.4))


def khung2(img, add, u, D):
    t3, t4, t6, t7, t9 = t(PD2, 3), t(PD2, 4), t(PD2, 6), t(PD2, 7), t(PD2, 9)
    # cận cảnh phân tử (0 → t3) rồi lần nữa lúc ô-xi cạn (t4 → t7)
    am = 1 - smooth(seg(u, t3 - 0.2, t3 + 0.4))
    am2 = smooth(seg(u, t4, t4 + 0.5)) * (1 - smooth(seg(u, t7 - 0.3, t7 + 0.3)))
    if am > 0.01 or am2 > 0.01:
        camm = cam_path(u, [(0.0, lk((0.0, 2.4, 3.4), (0, 0.6, 0), 40)), (D, lk((1.2, 2.0, 2.9), (0, 0.7, 0), 38))])
        m, s3 = G.scene(camm, 5, 40)
        o2 = 1.0 if u < t4 else 1.0 - 0.65 * seg(u, t4, t4 + 2.0)
        phan_ung(m, s3, add, u, max(am, am2), o2, ra_co=u > t4 + 0.5)
        G.flush(img, m, s3)
        if am > 0.5:
            G.nhan(img, camm, (0.0, 0.24, 0.0), "[C] than", u, 0.6, t(PD2, 1), dy=110)
            G.nhan(img, camm, (-1.0, 1.6, 0.5), "[O2] ô-xi", u, 0.9, t(PD2, 1), dy=-60)
    ar = 1 - max(am, am2)
    if ar > 0.01:
        cam = cam_path(u, [(t3 - 0.5, lk((3.2, 2.6, 4.6), (-0.3, 0.8, -0.6), 40)),
                           (t9, lk((2.7, 2.1, 3.6), (-0.2, 0.7, -0.8), 40)),
                           (D, lk((1.6, 1.5, 1.6), (0.2, 0.6, -1.0), 40))])
        m, s3 = G.scene(cam, 10, 60)
        G.ve_phong(m, s3, add, u, a=ar, breath=1.0)
        lv = 0.15 * seg(u, t3, t6) + 0.85 * smooth(seg(u, t6, D))
        G.dam_co(s3, u, lv, a=ar)
        G.flush(img, m, s3)
        o2v = 0.92 - 0.45 * smooth(seg(u, t3, D))
        G.gauge(img, 900, 760, 95, o2v, "ô-xi", red_from=1.1, a=ar * win_g(u, t3, None))
    G.chu_tren(img, "đủ ô-xi: [CO2]", u, t(PD2, 1), t3, y=380)
    G.chu_tren(img, "thiếu ô-xi: [CO]", u, t(PD2, 5), t7, y=380)
    G.chu_tren(img, "[không màu, không mùi]", u, t7, None, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD2)


def win_g(u, t0, t1):
    return smooth(seg(u, t0, t0 + 0.5)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - 0.4, t1)))


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Trong máu, [hồng cầu] chở ô-xi",
    "bằng [hemoglobin],",
    "mỗi phân tử có [bốn chỗ ngồi].",
    "Khí CO bám vào những chỗ đó",
    "[chặt hơn ô-xi]",
    "khoảng [hai trăm lần],",
    "và gần như [không chịu nhả ra].",
    "Máu vẫn đỏ, tim vẫn bơm,",
    "nhưng ô-xi [không còn được chở]",
    "tới [não và tim].",
])


def ve_mach(m, s3, add, u, a, bad=0.0):
    """Lòng mạch máu: hồng cầu trôi theo trục x."""
    m.draw(G.cylinder_mesh(2.2, 30, 48, caps=False), xform=G.Rz(math.pi / 2), color=(0.45, 0.05, 0.07),
           alpha=0.55 * a, glow=0.05)
    for i in range(26):
        x = ((u * 1.6 + 30 * G.hsh(i, 1)) % 30) - 15
        y = 1.5 * (G.hsh(i, 2) - 0.5) * 2 * 0.8
        z = 1.5 * (G.hsh(i, 3) - 0.5) * 2 * 0.8
        X = T((x, y, z)) @ G.R_axis((G.hsh(i, 4), 1, G.hsh(i, 5)), u * 0.5 + i) @ S(0.55)
        m.draw(G.rbc_mesh(), xform=X, color=G.mix(G.C_RBC, G.C_RBC_BAD, bad * (0.5 + 0.5 * G.hsh(i, 6))),
               alpha=a, glow=0.12)
        if G.hsh(i, 8) > 0.35 + 0.6 * bad:
            G.phan_tu(s3, (x + 0.2, y + 0.4, z + 0.2), "O2", a=a, r=0.07, rot=u + i)


def khung3(img, add, u, D):
    t1, t3, t7 = t(PD3, 1), t(PD3, 3), t(PD3, 7)
    av = 1 - smooth(seg(u, t1 - 0.2, t1 + 0.5))
    av2 = smooth(seg(u, t7 - 0.2, t7 + 0.5))
    ah = 1 - max(av, av2)
    if av > 0.01 or av2 > 0.01:
        camv = cam_path(u, [(0.0, lk((-6.0, 0.3, 0.6), (4, 0, 0), 55)), (t1 + 0.5, lk((-3.5, 0.2, 0.4), (4, 0, 0), 55)),
                            (t7 - 0.2, lk((-7, 0.6, 0.6), (4, 0, 0), 55)), (D, lk((-5, 0.4, 0.4), (4, 0, 0), 55))])
        m, s3 = G.scene(camv, 3, 30)
        ve_mach(m, s3, add, u, max(av, av2), bad=0.0 if u < t3 else smooth(seg(u, t7, t7 + 2)))
        G.flush(img, m, s3)
    if ah > 0.01:
        camh = cam_path(u, [(t1 - 0.3, lk((0.0, 0.8, 7.5), (0, 0, 0), 40)),
                            (t3, lk((2.2, 1.2, 4.8), (0, 0, 0), 40)),
                            (t7, lk((-2.5, 1.4, 4.6), (0, 0, 0), 40))])
        m, s3 = G.scene(camh, 3, 30)
        R = Ry(u * 0.25)
        co, o2, fl = [0] * 4, [0] * 4, [0] * 4
        tco = [t3 + 0.2, t(PD3, 4), t(PD3, 5), t(PD3, 6)]
        for i in range(4):
            cyc = 0.5 + 0.5 * math.sin(u * 2.2 + i * 1.6)
            o2[i] = cyc if u < tco[i] else max(0.0, cyc * (1 - seg(u, tco[i], tco[i] + 0.4)))
            co[i] = smooth(seg(u, tco[i] - 0.6, tco[i]))
            fl[i] = 1 - seg(u, tco[i], tco[i] + 0.5) if u >= tco[i] else 0.0
        # quay hemoglobin: vẽ trong hệ quay R bằng cách xoay vị trí chỗ gắn
        sites0 = G.HB_SITES
        G.HB_SITES = [G.apply(R, d) for d in sites0]
        G.ve_hemoglobin(m, s3, add, u, a=ah, co=co, o2=o2, flash=fl)
        G.HB_SITES = sites0
        G.flush(img, m, s3)
        if u < t3:
            for k in range(4):
                d = G.apply(R, sites0[k])
                G.nhan(img, camh, tuple(d * 1.5), "[%d]" % (k + 1), u, t(PD3, 2) + 0.25 * k, t3, dy=-40, size=48,
                       a=ah)
    G.chu_tren(img, "hemoglobin: [4 chỗ] chở ô-xi", u, t1, t3, y=380, size=68, width=1000)
    G.chu_tren(img, "CO bám chặt [gấp 200 lần]", u, t(PD3, 4), t7, y=380, size=70, width=1000)
    G.chu_tren(img, "não và tim [thiếu ô-xi]", u, t(PD3, 8), None, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD3)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Lúc đầu chỉ là [đau đầu],",
    "chóng mặt, buồn nôn,",
    "rất giống [cảm cúm].",
    "Nhưng [người đang ngủ]",
    "không nhận ra những dấu hiệu đó.",
    "Khi CO tăng thêm,",
    "[cơ bắp rã rời], đầu óc lơ mơ,",
    "có tỉnh cũng [không đứng dậy nổi].",
    "Vì thế, kể cả [hé cửa],",
    "đốt than trong phòng ngủ",
    "vẫn có thể [gây chết người].",
])


def khung4(img, add, u, D):
    t3, t5, t8 = t(PD4, 3), t(PD4, 5), t(PD4, 8)
    cam = cam_path(u, [(0.0, lk((2.4, 2.5, 2.6), (0.3, 0.5, -0.9), 40)),
                       (t3, lk((1.9, 1.6, 1.2), (0.5, 0.5, -1.2), 38)),
                       (t8 - 0.3, lk((1.7, 1.4, 1.0), (0.4, 0.5, -1.2), 38)),
                       (t8 + 1.0, lk((2.9, 2.6, 3.8), (-0.6, 0.8, -0.6), 40)),
                       (D, lk((2.7, 2.4, 3.5), (-0.6, 0.8, -0.6), 40))])
    m, s3 = G.scene(cam, 10, 60)
    door = 0.13 * smooth(seg(u, t8, t8 + 1.0))
    G.ve_phong(m, s3, add, u, door=door, breath=1.0 - 0.6 * seg(u, t5, D))
    lv = 0.5 + 0.5 * seg(u, 0, D)
    G.dam_co(s3, u, lv, door=door)
    G.flush(img, m, s3)
    v = 0.12 + 0.86 * smooth(seg(u, 0.3, D - 1.0))
    G.thanh_do(img, 120, 1120, 640, v, [(0.2, "đau đầu"), (0.55, "lơ mơ"), (0.85, "mất ý thức")])
    G.chu_tren(img, "CO trong máu", u, 0.3, None, y=1200, size=40, width=400)
    G.chu_tren(img, "triệu chứng [giống cảm cúm]", u, 0.2, t3, y=380, size=72, width=1000)
    G.chu_tren(img, "người ngủ [không nhận ra]", u, t3, t8, y=380, size=76, width=1000)
    G.chu_tren(img, "hé cửa [vẫn không an toàn]", u, t8, None, y=380, size=72, width=1000)
    G.phu_de_khung(img, u, PD4)
