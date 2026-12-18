"""Khung 3 · Hạt giống ngủ dưới cát: mặt cắt đất, hạt và củ ngủ, năm tháng trôi, nước ngấm xuống đánh thức."""
from functools import lru_cache

import numpy as np

from core.hoat_hinh import out_cubic, seg
from .. import visuals as G
from ..visuals import E, GOLD, SNOW, vector_layer

D3 = 12.31
PD3 = G.cum(D3, [
    ("Nhưng mưa [không mang hoa tới].", 0.0),
    ("[Hạt giống] và những [củ cây nhỏ]", 1.4),
    ("đã nằm sẵn dưới lớp đất từ lâu,", 3.55),
    ("im lìm như [đang ngủ].", 5.45),
    ("Chúng có thể chờ [hàng chục năm].", 7.12),
    ("Chỉ khi nước [ngấm đủ sâu],", 8.98),
    ("chúng mới [thức dậy].", 10.72),
])
T_XUONG = 1.2          # máy chui xuống lòng đất
MAT = 520.             # mặt đất trên màn hình khi đã ở mặt cắt
T_NUOC, T_CHAM = 9.0, 10.5


@lru_cache(maxsize=1)
def vat():
    """Vị trí cố định của hạt (x, y, góc, cỡ) và củ (x, y, cỡ) trong mặt cắt."""
    rng = np.random.default_rng(5)
    hats = [(x, y, rng.uniform(-.9, .9), rng.uniform(.8, 1.15))
            for x, y in ((170, 720), (330, 660), (450, 790), (610, 690), (760, 760), (900, 670), (250, 860), (840, 880))]
    cus = [(390, 960, 1.0), (700, 1000, .9), (150, 1040, .8)]
    return hats, cus


def mat_cat(d, y0, a, u):
    """Mặt cắt đất: ba lớp, sỏi nhỏ, vạch kính bể."""
    d.rect("e2b679/c8904f", 0, y0, 1080, 160, a, k=0)
    d.rect("b97c45/8a5a2e", 0, y0 + 160, 1080, 300, a, k=0)
    d.rect("7a4e2a/4a2e16", 0, y0 + 460, 1080, 900, a, k=0)
    rng = np.random.default_rng(9)
    for _ in range(90):
        x, y = rng.uniform(0, 1080), y0 + rng.uniform(10, 900)
        d.oval("d8b48a", x, y, rng.uniform(3, 9), rng.uniform(2, 6), a=.35 * a)
    d.line("fff2d8", 4, (0, y0), (1080, y0), a=.7 * a)


def khung3(img, add, u, D):
    # Máy chui từ mặt đất xuống: mọi thứ trượt lên theo dy
    dy = -420 * (1 - out_cubic(seg(u, T_XUONG, T_XUONG + 1.2)))
    G.nen(img, hz=.32, dim=.1)
    y0 = MAT - dy                          # mặt đất: 940 → 520
    hats, cus = vat()
    nuoc = out_cubic(seg(u, T_NUOC, T_NUOC + 1.6))
    front = y0 + 40 + 560 * nuoc           # mép nước ngấm
    with vector_layer(img) as d:
        # mưa trên mặt đất lúc đầu
        if u < 2.4:
            rng = np.random.default_rng(3)
            a = 1 - E(u, 1.6, 2.4)
            for x, p in zip(rng.uniform(0, 1080, 90), rng.random(90)):
                y = 200 + ((p + 1.6 * u) % 1.) * (y0 - 200)
                d.line("cfeaff", 3, (x, y), (x - 8, y + 30), a=.5 * a)
        mat_cat(d, y0, 1., u)
        # nước ngấm: lớp xanh lam bán trong suốt với mép gợn
        if nuoc > 0:
            xs = np.linspace(0, 1080, 60)
            edge = front + 16 * np.sin(xs * .02 + 2 * u)
            pts = [(0, y0)] + [(x, y) for x, y in zip(xs, edge)] + [(1080, y0)]
            d.shape("4a2a10", *pts, a=.5, k=0)
            d.shape("5ec8f0/2a88c8", *pts, a=.08, k=0)
            G.duong(d, "bfe6ff", 3, xs, edge, a=.7)
        for i, (x, y, r, s) in enumerate(hats):
            yy = y - (MAT - y0)
            cham = E(front, yy - 10, yy + 20)
            nut = E(u, T_CHAM + .1 * i, T_CHAM + .1 * i + .5) * cham
            lac = .06 * np.sin(3 * u + i) * nut
            G.hat(d, x, yy, s * 1.3, 1., r + lac, nut)
            if nut > 0:
                h = 70 * out_cubic(seg(u, T_CHAM + .1 * i + .3, T_CHAM + .1 * i + 1.4)) * cham
                G.mam(d, x, yy - 18, h, cham, la=E(h, 40, 70))
        for i, (x, y, s) in enumerate(cus):
            yy = y - (MAT - y0)
            cham = E(front, yy - 30, yy + 10)
            G.cu(d, x, yy, s * 1.3, 1.)
            if cham > 0:
                h = 90 * out_cubic(seg(u, T_CHAM + .5 + .2 * i, T_CHAM + 1.7 + .2 * i)) * cham
                G.mam(d, x, yy - 52, h, cham, la=E(h, 50, 90))
        # đồng hồ năm tháng: vòng quay nhanh
        ca = E(u, 7.1, 7.4) * (1 - E(u, 9.0, 9.4))
        if ca > 0:
            cx, cy = 540, 400
            d.oval("2a1a10", cx, cy, 92, a=.82 * ca)
            G.vong(d, cx, cy, 92, GOLD, 5, ca)
            th = (u - 7.1) * 9.
            d.line(SNOW, 6, (cx, cy), (cx + 62 * np.sin(th), cy - 62 * np.cos(th)), a=ca)
            d.line(SNOW, 8, (cx, cy), (cx + 40 * np.sin(th / 12), cy - 40 * np.cos(th / 12)), a=ca)
    # z z z trên hạt và củ đang ngủ
    ng = E(u, 5.4, 5.8) * (1 - E(u, T_CHAM - .2, T_CHAM + .2))
    for i, (x, y, r, s) in enumerate(hats[:5]):
        G.zzz(img, x + 26, y - (MAT - y0) - 30, u + i * .37, ng)
    G.tag(img, "Hạt giống", hats[1][0], hats[1][1] - (MAT - y0) - 70, E(u, 1.6, 1.9) * (1 - E(u, 5.2, 5.5)), 28)
    G.tag(img, "Củ", cus[0][0], cus[0][1] - (MAT - y0) + 90, E(u, 2.9, 3.2) * (1 - E(u, 5.2, 5.5)), 28)
    G.tag(img, "Nước ngấm xuống", 540, front + 60, E(u, T_NUOC + .2, T_NUOC + .5) * (1 - E(u, 11.3, 11.6)), 28,
          nen_c="0e4a86")
    G.tieu_de(img, "HẠT GIỐNG [ĐANG NGỦ]", u, 5.45, 7.0, y=250)
    G.tieu_de(img, "CHỜ [HÀNG CHỤC NĂM]", u, 7.45, 9.0, y=230)
    G.tieu_de(img, "[THỨC DẬY]", u, 10.8, D, y=250)
    G.ghi_chu(img, "Mặt cắt minh họa, không theo tỷ lệ", E(u, T_XUONG, T_XUONG + .5))
    G.cap(img, u, PD3)
