"""Khung 1–4: không bao giờ tỉnh dậy · lửa thiếu ô-xi · kẻ chiếm chỗ trong máu · vì sao người ngủ không tỉnh.
khungN(img, add, u, D): u = giây hoạt hình gốc (3,5 tiếng/giây). Mốc hình bám mốc cụm phụ đề PDn[i][1]."""

import math

import numpy as np

from core.engine import RECT
from core.hoat_hinh import out_back
from core.khong_gian import cam_path
from audio.am_thanh import impact_shake
from .. import visuals as G
from ..visuals import T, S, Ry, seg, smooth, lk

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
