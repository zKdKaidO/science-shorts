"""Khung 1–4: nhà tắm thành bẫy điện · thanh đốt bị thủng · nước và người ướt dẫn điện · vài chục mA là đủ.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT
from core.khong_gian import cam_path
from am_thanh.am_thanh import impact_shake
import the_gioi as G
from the_gioi import T, S, Rx, Ry, Rz, seg, smooth, lk

N_NT = "Ảnh minh hoạ: vòi sen trong nhà tắm, Đức\nKritzolina, CC BY-SA 4.0, Wikimedia Commons"
N_VS = "Ảnh minh hoạ: vòi sen\nJovanCormac, CC BY 2.0, Wikimedia Commons"
N_BM = "Ảnh minh hoạ: bình nước nóng trực tiếp mở nắp, Đức\nMattes, phạm vi công cộng, Wikimedia Commons"
N_TD = "Ảnh minh hoạ: thanh đốt điện bám cặn\nDmitry G, CC BY-SA 3.0, Wikimedia Commons"


def t(ds, i):
    return ds[i][1]


def hien(u, t0, t1=None, f=0.4):
    return smooth(seg(u, t0, t0 + f)) * (1.0 if t1 is None else 1 - smooth(seg(u, t1 - f, t1)))


def cam_nha_tam(u, keys):
    return cam_path(u, [(tk, lk(e, g, 40)) for tk, e, g in keys])


CAM_RONG = ((-2.6, 2.4, 3.6), (0.2, 1.1, -0.8))
CAM_NGUOI = ((-1.3, 1.6, 2.2), (0.35, 1.0, -0.6))


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Hồi [tháng 8], ở [Hải Phòng],",
    "hai vợ chồng được phát hiện [tử vong] trong nhà,",
    "nghi bị [điện giật]",
    "do rò điện từ [bình nước nóng]",
    "có thanh đốt điện.",
    "Mùa lạnh, gần như nhà nào",
    "cũng bật [bình nóng lạnh] mỗi ngày.",
    "Vậy điện từ một chiếc [bình kín]",
    "đi vào người [bằng cách nào]?",
])


def khung1(img, add, u, D):
    b = [-0.4, t(PD1, 2), t(PD1, 5), t(PD1, 7), D + 0.5]
    a0 = G.anh(img, "nha_tam.jpg", u, b[0], b[1] + 0.3, cx=0.5, cy=0.4, z=(0.96, 1.08))
    a1 = G.anh(img, "voi_sen.jpg", u, b[1], b[2] + 0.3, cx=0.5, cy=0.5, z=(1.08, 0.96))
    a2 = G.anh(img, "binh_mo.jpg", u, b[2], b[3] + 0.3, cx=0.5, cy=0.5, z=(0.96, 1.08))
    a3 = G.anh(img, "thanh_dot_can.jpg", u, b[3], b[4], cx=0.5, cy=0.5, z=(0.95, 1.08))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_NT), (a1, N_VS), (a2, N_BM), (a3, N_TD)]:
        G.nguon(img, n, a)
    G.chu_tren(img, "Hải Phòng: [2 vợ chồng]", u, t(PD1, 0), t(PD1, 3), y=360, size=70, width=1040)
    G.chu_tren(img, "tử vong", u, t(PD1, 1) + 0.4, t(PD1, 3), y=460, size=64)
    G.chu_tren(img, "[nghi rò điện]", u, t(PD1, 3), t(PD1, 5), y=360, size=76, width=1040)
    G.chu_tren(img, "bình nước nóng", u, t(PD1, 3) + 0.3, t(PD1, 5), y=460, size=64, width=1040)
    G.chu_tren(img, "mùa lạnh: [bật bình mỗi ngày]", u, t(PD1, 5), t(PD1, 7), y=380, size=56, width=1040)
    G.chu_tren(img, "điện [vào người]", u, t(PD1, 7), None, y=360, size=84, width=1040)
    G.chu_tren(img, "bằng cách nào?", u, t(PD1, 8), None, y=470, size=70, width=1040)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 2), 4.0)


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Trong bình có [một thanh đốt]:",
    "dây điện trở nằm trong [ống kim loại],",
    "chèn đầy [bột cách điện],",
    "ngâm thẳng [trong nước].",
    "Sau nhiều năm,",
    "[cặn và gỉ] ăn thủng ống bọc.",
    "[Nước ngấm vào],",
    "và điện bắt đầu [rò ra] cả khối nước trong bình,",
    "theo đường ống ra tới [vòi sen].",
])


def khung2(img, add, u, D):
    t1, t3, t4, t5, t6, t7, t8 = (t(PD2, i) for i in (1, 3, 4, 5, 6, 7, 8))
    ab = 1 - smooth(seg(u, t1 - 0.2, t1 + 0.3)) + smooth(seg(u, t7 - 0.2, t7 + 0.3))
    ab = min(1.0, ab) * (1 - smooth(seg(u, t8 - 0.2, t8 + 0.3)))
    ac = (1 - smooth(seg(u, t7 - 0.2, t7 + 0.3))) * smooth(seg(u, t1 - 0.2, t1 + 0.3))
    an = smooth(seg(u, t8 - 0.2, t8 + 0.3))
    if ab > 0.01:
        cam = cam_path(u, [(0.0, lk((1.2, 1.6, 5.6), (0, 0, 0), 40)), (t1, lk((-0.6, 1.0, 4.6), (0, 0, 0), 40)),
                           (t7, lk((1.0, 1.4, 5.4), (0, 0, 0), 40)), (D, lk((0.4, 1.0, 5.0), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_binh_cat(m, s3, add, u, a=ab, heat=0.6, leak=smooth(seg(u, t7, t8)))
        G.flush(img, m, s3)
        if u < t1:
            G.nhan(img, cam, (0.0, 0.42, 0.0), "[thanh đốt]", u, 0.4, t1, dy=-60, size=46)
    if ac > 0.01:
        cam = cam_path(u, [(t1 - 0.2, lk((-1.6, 1.4, 3.6), (0.1, 0.2, 0), 40)), (t4, lk((1.0, 1.6, 3.4), (0.1, 0.3, 0), 40)),
                           (t7, lk((0.6, 1.8, 2.6), (0.1, 0.45, 0.2), 40))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_mat_cat_thanh_dot(m, s3, add, u, a=ac, gi=smooth(seg(u, t4, t5 + 0.6)), thung=smooth(seg(u, t5 + 0.4, t6)),
                               nuoc_vao=hien(u, t6, None), leak=smooth(seg(u, t6 + 0.5, t7)))
        G.flush(img, m, s3)
        G.nhan(img, cam, (-1.2, 0.0, 0.0), "[dây điện trở]", u, t1 + 0.2, t4, dy=-170, size=40, a=ac)
        G.nhan(img, cam, (0.9, -0.42, 0.2), "ống kim loại", u, t1 + 0.4, t4, dy=110, size=40, a=ac)
        G.nhan(img, cam, (-0.6, -0.3, 0.3), "[bột cách điện]", u, t(PD2, 2), t4, dy=170, size=40, a=ac)
    if an > 0.01:
        cam = cam_nha_tam(u, [(t8 - 0.2, (-1.4, 2.2, 2.6), (0.6, 1.4, -0.9)), (D, (-1.8, 2.3, 3.0), (0.5, 1.3, -0.9))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_nha_tam(m, s3, add, u, a=an, nguoi=0.0)
        G.cham_chay(s3, add, G.DUONG_NGUOI[:7], u, n=16, toc=0.5, a=an)
        G.flush(img, m, s3)
    G.chu_tren(img, "thanh đốt [ngâm trong nước]", u, 0.2, t4, y=380, size=58, width=1040)
    G.chu_tren(img, "gỉ [ăn thủng] ống bọc", u, t4, t7, y=380, size=76, width=1040)
    G.chu_tren(img, "điện [rò ra nước]", u, t7, None, y=380, size=84, width=1040)
    G.phu_de_khung(img, u, PD2)


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "Nước tinh khiết [dẫn điện kém],",
    "nhưng nước máy có [muối khoáng hoà tan],",
    "đầy những [hạt mang điện].",
    "Khi tắm, [da ướt],",
    "điện trở của cơ thể [giảm đi nhiều lần].",
    "Người đứng trên [sàn ướt],",
    "tay cầm vòi sen,",
    "trở thành [một đoạn dây nối]",
    "giữa nước có điện và [mặt đất].",
])


def khung3(img, add, u, D):
    t1, t2, t3, t5, t7 = (t(PD3, i) for i in (1, 2, 3, 5, 7))
    aw = 1 - smooth(seg(u, t3 - 0.2, t3 + 0.3))
    if aw > 0.01:
        cam = cam_path(u, [(0.0, lk((0, 0, 6.5), (0, 0, 0), 40)), (t3, lk((0.8, 0.5, 5.4), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        for i in range(26):
            p = ((G.hsh(i, 1) - 0.5) * 3.2 + 0.15 * math.sin(u * 0.7 + i), (G.hsh(i, 2) - 0.5) * 5.0 + 0.15 * math.cos(u * 0.6 + i),
                 (G.hsh(i, 3) - 0.5) * 2.0)
            G.phan_tu_nuoc(s3, p, u * 0.8 + i, a=aw)
        ai = smooth(seg(u, t1, t1 + 0.8))
        for i in range(12):
            ten, c, r = G.ION_LOAI[i % 3]
            p = ((G.hsh(i, 4) - 0.5) * 3.0 + 0.25 * math.sin(u * 0.9 + i), (G.hsh(i, 5) - 0.5) * 4.6, 0.6 + 0.4 * G.hsh(i, 6))
            s3.sphere(p, r * ai + 0.001, c, a=aw * ai)
            s3.glow(add, p, 0.3 * ai * aw, (1.0, 1.0, 1.0))
        G.flush(img, m, s3)
        for i in range(3):
            ten, c, r = G.ION_LOAI[i]
            p = ((G.hsh(i, 4) - 0.5) * 3.0 + 0.25 * math.sin(u * 0.9 + i), (G.hsh(i, 5) - 0.5) * 4.6, 0.6 + 0.4 * G.hsh(i, 6))
            G.nhan(img, cam, p, "[%s]" % ten, u, t1 + 0.6 + 0.2 * i, t3, dy=-50, size=42, a=aw)
    an = 1 - aw
    if an > 0.01:
        cam = cam_nha_tam(u, [(t3 - 0.2, CAM_NGUOI[0], CAM_NGUOI[1]), (t5, (-1.6, 1.4, 2.6), (0.3, 0.9, -0.6)),
                              (D, (-2.2, 1.8, 3.2), (0.3, 0.9, -0.7))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_nha_tam(m, s3, add, u, a=an, run=smooth(seg(u, t7, t7 + 0.5)))
        G.cham_chay(s3, add, G.DUONG_NGUOI, u, n=int(26 * smooth(seg(u, t7 - 0.5, t7 + 0.5))), toc=0.45, a=an)
        G.flush(img, m, s3)
        if u < t5 + 0.6:
            v = 0.85 - 0.7 * smooth(seg(u, t(PD3, 4), t(PD3, 4) + 1.2))
            G.gauge(img, 860, 760, 100, v, "điện trở da", red_from=1.1, a=an * hien(u, t3, t5 + 0.6))
        G.nhan(img, cam, (0.25, 0.02, -0.2), "[sàn ướt]", u, t5, t7, dy=60, size=44, a=an)
    G.chu_tren(img, "nước máy có [ion]", u, t1, t3, y=380, size=84, width=1040)
    G.chu_tren(img, "da ướt: [điện trở giảm]", u, t3, t5 + 0.6, y=380, size=72, width=1040)
    G.chu_tren(img, "dòng điện [đi qua tim]", u, t7, None, y=380, size=76, width=1040)
    G.phu_de_khung(img, u, PD3)
    return impact_shake(u, t7, 3.0)


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Chỉ khoảng [1 mA],",
    "bạn đã thấy [tê].",
    "Khoảng [10 mA],",
    "cơ tay [co cứng],",
    "[không buông được] vòi sen.",
    "[Vài chục mA] đi qua tim",
    "trong [một phần ba giây]",
    "có thể làm [tim rung loạn],",
    "không còn bơm máu.",
    "Trong khi một chiếc [quạt bàn]",
    "đã dùng hơn [200 mA].",
])


def khung4(img, add, u, D):
    t2, t5, t7, t9 = t(PD4, 2), t(PD4, 5), t(PD4, 7), t(PD4, 9)
    cam = lk((0, 0.3, 6.0), (0.55, 0.3, 0), 40)
    m, s3 = G.scene(cam, 10, 40)
    rung = smooth(seg(u, t7, t7 + 0.6))
    G.ve_tim(m, s3, add, T((1.1, 0.3, 0)) @ S(0.9), u, rung=rung)
    G.flush(img, m, s3)
    v = 0.05
    for tk, vk in [(0.3, 0.22), (t2, 0.48), (t5, 0.74), (t9, 0.97)]:
        v += (vk - v) * smooth(seg(u, tk, tk + 0.9))
    G.thanh_do(img, 120, 1150, 600, v, [(0.2, "1 mA: [tê]"), (0.46, "10 mA: [không buông được]"),
                                        (0.72, "30–50 mA: [tim rung loạn]"), (0.95, "quạt bàn: 230 mA")],
               mau=(1.0, 0.55, 0.15))
    G.chu_tren(img, "dòng qua người", u, 0.2, None, y=1220, size=36, width=400)
    G.chu_tren(img, "1 mA: [tê]", u, 0.2, t2, y=380, size=90, width=1040)
    G.chu_tren(img, "10 mA: [không buông được]", u, t2, t5, y=380, size=68, width=1040)
    G.chu_tren(img, "vài chục mA: [tim rung loạn]", u, t5, t9, y=380, size=64, width=1040)
    G.chu_tren(img, "quạt bàn: [hơn 200 mA]", u, t9, None, y=380, size=72, width=1040)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t7, 4.0)
