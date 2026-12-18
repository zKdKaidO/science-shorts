"""Khung 1–4: nhà tắm thành bẫy điện · thanh đốt bị thủng · nước và người ướt dẫn điện · vài chục mA là đủ.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Rx, Ry, Rz, seg, smooth, lk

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
