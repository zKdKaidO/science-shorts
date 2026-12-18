"""Khung 1–4: thứ ăn được · nồi cháo khổng lồ · cá ngạt thở · nước đen không hẳn vì thuốc nhuộm.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""
import math

import numpy as np

from audio.am_thanh import impact_shake
from core.engine import RECT, circle
from core.hoat_hinh import out_back
from core.khong_gian import cam_path
from core.the_chu import formula_card, pop_in
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk


def t(ds, i):
    return ds[i][1]


# =====================================================================  KHUNG 1
PD1 = G.cum(0.2, [
    "Thành phố [Hồ Chí Minh]",
    "vừa [cắt điện năm cơ sở] gây ô nhiễm:",
    "[ba xưởng giặt] quần jean",
    "và [hai xưởng xay rửa nhựa].",
    "Thấy nước thải [đen ngòm],",
    "ai cũng nghĩ tới [chất độc].",
    "Nhưng có một thứ trong đó",
    "vốn [ăn được],",
    "mà vẫn [giết được cả dòng kênh].",
])
XUONG = [(-3.3, 0, 0), (-1.65, 0, 0.15), (0.0, 0, 0), (1.65, 0, 0.15), (3.3, 0, 0)]


# =====================================================================  KHUNG 2
PD2 = G.cum(0.2, [
    "Thứ đó là [tinh bột],",
    "cùng loại chất có trong [bát cơm].",
    "Trước khi dệt, [sợi vải jean]",
    "thường được [hồ tinh bột]",
    "cho cứng, khỏi đứt.",
    "Tới lúc [giặt],",
    "lớp hồ ấy [bị rửa trôi].",
    "Nước thải khi đó giống",
    "một [nồi cháo loãng] khổng lồ,",
    "đổ thẳng [ra kênh].",
])


def bat_com(m, s3, add, u, a=1.0):
    """Bát cơm 3D: lòng bát (lathe) + hạt cơm (cầu dẹt trắng kem) vun đầy."""
    m.draw(G.lathe([(0.0, -0.55), (0.45, -0.55), (0.5, -0.5), (0.95, 0.05), (1.0, 0.12), (0.93, 0.12),
                    (0.45, -0.44), (0.0, -0.44)], 48), color=(0.85, 0.88, 0.95), alpha=a, metal=0.1)
    for i in range(110):
        ang = i * 2.39996
        rr = 0.85 * math.sqrt((i + 0.5) / 110)
        y = 0.12 + 0.28 * (1 - (rr / 0.9) ** 2)
        X = T((rr * math.cos(ang), y, rr * math.sin(ang))) @ G.R_axis((G.hsh(i, 1), 1, G.hsh(i, 2)), i) @ S((0.07, 0.04, 0.04))
        m.draw(G.sphere_mesh(1.0, 10), xform=X, color=G.C_STARCH, alpha=a, glow=0.15)


def soi_vai(m, s3, add, u, ho, a=1.0, thoi=None):
    """Ba sợi chỉ jean song song (xanh chàm) + lớp hồ tinh bột trắng kem bọc ngoài (ho 0..1)."""
    for k in range(3):
        y = (k - 1) * 0.42
        m.draw(G.soi_mesh(0.09, 4.4, k * 0.7), xform=T((0, y, 0)) @ Rx(u * 0.15), color=(0.20, 0.30, 0.78),
               alpha=a, metal=0.1)
        if ho > 0.01:
            m.draw(G.cylinder_mesh(0.17, 4.4 * ho, 28), xform=T((-2.2 + 2.2 * ho, y, 0)) @ Rz(math.pi / 2),
                   color=G.C_STARCH, alpha=0.38 * a, glow=0.1)
    if thoi is not None and 0 < thoi < 1:                      # thoi dệt lướt ngang
        z = -2.5 + 5.0 * thoi
        m.draw(G.loft_t(((-0.5, 0, 0, 0.02, 0.02), (-0.3, 0, 0, 0.12, 0.1), (0.3, 0, 0, 0.12, 0.1),
                         (0.5, 0, 0, 0.02, 0.02))), xform=T((0.4, -0.85, z)) @ Ry(math.pi / 2),
               color=(0.62, 0.42, 0.25), alpha=a)


def long_giat(m, s3, add, u, a, roi):
    """Lồng giặt quay (nhìn dọc trục), mảnh vải jean lộn nhào, vảy hồ trắng bong ra (roi 0..1)."""
    goc = u * 2.2
    m.draw(G.long_giat(), xform=Rx(math.pi / 2) @ Ry(goc), color=G.C_STEEL, metal=0.7, alpha=0.9 * a)
    for k in range(24):
        ang = goc + k * 2 * math.pi / 24
        m.draw(G.sphere_mesh(0.07, 10), xform=T((1.28 * math.cos(ang), 1.28 * math.sin(ang), 0.3)),
               color=(0.1, 0.1, 0.12), alpha=a)
    for i in range(5):
        ang = goc * 0.8 + i * 1.3
        rr = 0.75 + 0.2 * math.sin(u * 2 + i)
        X = T((rr * math.cos(ang), rr * math.sin(ang), 0.2 * (i % 3 - 1))) @ Rz(ang * 1.5) @ Rx(i)
        m.draw(G.box_mesh((0.7, 0.05, 0.5), bevel=0.02), xform=X, color=(0.18, 0.28, 0.66), alpha=a)
    for i in range(60):
        if G.hsh(i, 5) > roi:
            continue
        ph = (u * 0.35 + G.hsh(i, 1)) % 1.0
        ang = goc * 0.6 + i * 0.9 + ph * 2
        rr = 0.3 + 0.9 * ph
        s3.sphere((rr * math.cos(ang), rr * math.sin(ang), 0.5 * (G.hsh(i, 2) - 0.5)), 0.05, G.C_STARCH,
                  a=a * (1 - ph * 0.4))


# =====================================================================  KHUNG 3
PD3 = G.cum(0.2, [
    "[Vi khuẩn] gặp cháo thì ăn,",
    "[sinh sôi], và [thở].",
    "Chúng thở bằng chính [ô-xi của cá].",
    "Mà nước vốn [rất nghèo ô-xi]:",
    "một lít nước chỉ chứa",
    "khoảng [một phần ba mươi]",
    "so với một lít [không khí].",
    "Nên cá có thể chết",
    "mà [không hề trúng độc].",
    "Nó [chết ngạt].",
])
HAT3 = [(1.6 * math.cos(i * 2.4) * math.sqrt((i + .5) / 9), 0.9 * math.sin(i * 1.7), 1.2 * math.sin(i * 2.4) * math.sqrt((i + .5) / 9))
        for i in range(9)]


# =====================================================================  KHUNG 4
PD4 = G.cum(0.2, [
    "Hết ô-xi, [một nhóm vi khuẩn khác]",
    "lên thay.",
    "Chúng thở bằng [sun-phát]",
    "và nhả ra [khí mùi trứng thối].",
    "Khí này gặp [sắt] trong bùn",
    "thì tạo ra [chất màu đen].",
    "Nên kênh đen [không hẳn vì thuốc nhuộm].",
    "Còn khí ấy khi [quá đậm đặc]",
    "sẽ làm [mũi tê liệt]:",
    "hết ngửi thấy mùi,",
    "nhưng [không hề hết độc].",
])
FE = [(2.6 * (G.hsh(i, 11) - 0.5) * 1.6, 0.4 + 2.0 * G.hsh(i, 12), -1.2 * G.hsh(i, 13)) for i in range(14)]


def bun(m, a=1.0):
    m.draw(G.box_mesh((14, 1.0, 8), bevel=0.1), xform=T((0, -1.9, -1)), color=(0.20, 0.15, 0.10), alpha=a)
    for i in range(30):
        m.draw(G.sphere_mesh(0.25, 12), xform=T((8 * (G.hsh(i, 1) - 0.5), -1.42, -3 * G.hsh(i, 2) + 0.5)) @ S((1.3, 0.4, 1)),
               color=(0.24, 0.18, 0.12), alpha=a)
