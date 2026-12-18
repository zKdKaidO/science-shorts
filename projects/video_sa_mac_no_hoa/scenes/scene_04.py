"""Khung 4 · Cuộc chạy đua: tua nhanh mầm → hoa → hạt, đất khô dần; ảnh hoa thật; sơ đồ lá giữ nước."""
import numpy as np

from core.hoat_hinh import out_cubic, seg
from .. import visuals as G
from ..visuals import E, vector_layer

D4 = 13.16
PD4 = G.cum(D4, [
    ("Rồi [một cuộc chạy đua] bắt đầu.", 0.0),
    ("Cây phải [mọc], [nở hoa]", 1.48),
    ("và kịp [kết hạt] trước khi [đất khô].", 3.36),
    ("Để không thua cuộc,", 5.84),
    ("lá cây phải phủ [lông mịn]", 7.04),
    ("hoặc một [lớp sáp dày] như áo mưa,", 8.58),
    ("[giữ chặt] từng giọt nước bên trong.", 10.74),
])
T_ANH, T_LA = 5.75, 7.0
GROUND = 1060.


def cay(d, x, u, a):
    """Một cây tua nhanh theo u: thân, lá, nụ, hoa, rồi hạt rơi."""
    g = out_cubic(seg(u, 1.4, 2.6))                 # mọc
    h = 40 + 330 * g
    d.line("4c9a50", 9, (x, GROUND), (x + 10, GROUND - h * .5, x - 8, GROUND - h * .8, x, GROUND - h), a=a)
    for j in range(3):
        la = E(u, 1.7 + .25 * j, 2.3 + .25 * j)
        if la > 0:
            sx = 1 if j % 2 else -1
            yy = GROUND - h * (.3 + .2 * j)
            with d.group(x, yy, r=sx * .5, s=la):
                d.shape("8fe08a/3e9a48", (0, 0), (sx * 30, -36, sx * 90, -34, sx * 104, 0),
                        (sx * 80, 20, sx * 30, 18, 0, 0), a=a)
    mo = E(u, 2.6, 3.3)                              # nở hoa
    tan = E(u, 4.1, 4.7)                             # hoa tàn → hạt
    if g > .9:
        G.hoa(d, x, GROUND - h, 70 * (1 - .6 * tan), a * (1 - .8 * tan), mo)
    if tan > 0:
        for k in range(5):
            p = seg(u, 4.4 + .12 * k, 5.2 + .12 * k)
            if p > 0:
                xx = x - 40 + 20 * k + 30 * p * (k - 2)
                yy = GROUND - h + (h - 6) * p ** 2
                G.hat(d, xx, yy, .55, a, 2.2 * p * (k - 2))


def thanh_am(d, img, u, a):
    """Thanh 'đất còn ẩm' tụt dần."""
    if a <= 0:
        return
    x0, y0, w, h = 190, 1180, 700, 34
    v = 1 - .92 * E(u, 1.2, 5.3)
    d.rect("1a1208", x0, y0, w, h, .8 * a)
    d.rect("8fd6ff/2f8fe0" if v > .3 else "ffb35a/c2571a", x0 + 4, y0 + 4, (w - 8) * v, h - 8, a, k=1)


def la_cat(d, u, a):
    """Mặt cắt một chiếc lá: nửa trái phủ lông mịn, nửa phải phủ lớp sáp; giọt nước bên trong bị giữ lại."""
    if a <= 0:
        return
    cx, cy, w, h = 540, 820, 860, 300
    x0, y0 = cx - w / 2, cy - h / 2
    d.rect("9fe39a/4fae58/2e7a3a", x0, y0, w, h, a, k=0)            # thịt lá
    for i in range(9):                                                # tế bào
        for j in range(3):
            d.oval("b8f0b0/5cbf62", x0 + 50 + 95 * i, y0 + 60 + 90 * j, 40, 34, a=.55 * a, k=2)
    # nửa trái: lông mịn
    lo = E(u, 7.8, 8.4)
    for i in range(22):
        x = x0 + 14 + 19 * i
        ln = 70 * lo * (.8 + .3 * np.sin(i * 1.7))
        d.line("f2f6ee", 4, (x, y0), (x - 10 + 6 * np.sin(u * 2 + i), y0 - ln * .55, x + 6, y0 - ln), a=.9 * a * lo)
    # nửa phải: lớp sáp bóng
    sap = E(u, 9.2, 9.8)
    if sap > 0:
        d.rect("ffffff/dff3ff", cx + 4, y0 - 26 * sap, w / 2 - 4, 26 * sap, .75 * a, k=0)
        d.line("ffffff", 4, (cx + 30, y0 - 20 * sap), (cx + w / 2 - 30, y0 - 20 * sap), a=.8 * a * sap)
    d.line("1f5a28", 4, (cx, y0 - 30), (cx, y0 + h), a=.5 * a)
    # giọt nước trong lá: cố bay lên, bị chặn, dội xuống
    for k in range(6):
        x = x0 + 90 + 140 * k
        ph = ((u * .7 + k * .37) % 1.)
        chan = max(lo if x < cx else sap, 0.)
        lift = 70 * ph * (1 - chan) - 22 * chan * np.sin(ph * np.pi)
        y = y0 + 70 - lift
        G.giot(d, x, y, .9, a * (1 - .5 * (1 - chan) * ph))
        if chan < .5:   # trước khi có lớp bảo vệ: hơi nước thoát ra
            d.line("cfeaff", 3, (x, y0 - 10 - 80 * ph), (x, y0 - 40 - 80 * ph), a=.5 * a * (1 - chan) * (1 - ph))


def khung4(img, add, u, D):
    aA = 1 - E(u, T_ANH, T_ANH + .35)
    if aA > 0:
        G.nen(img, hz=.55, warm=.25 * E(u, 2, 5.5))
        with vector_layer(img) as d:
            cay(d, 540, u, aA)
            thanh_am(d, img, u, aA)
        G.nho(img, "ĐẤT CÒN ẨM", 540, 1150, aA * E(u, 1.2, 1.5), 26)
        G.tieu_de(img, "[MỌC]", u, 1.5, 2.55)
        G.tieu_de(img, "[NỞ HOA]", u, 2.6, 3.95)
        G.tieu_de(img, "[KẾT HẠT]", u, 4.0, T_ANH)
        G.tag(img, "Tua nhanh", 540, 500, aA * E(u, .4, .7), 26)
        G.ghi_chu(img, "Hình minh họa", aA)
    # B · ảnh hoa thật pata de guanaco
    aB = E(u, T_ANH, T_ANH + .35) * (1 - E(u, T_LA, T_LA + .35))
    if aB > 0:
        G.anh_doc(img, "pata_doc.jpg", u, T_ANH, T_LA + .35, aB, 1.0, 1.1)
        G.toi(img, bot=1., top=.5, vig=.3)
        G.tag(img, "Hoa pata de guanaco", 540, 330, aB * E(u, 5.95, 6.25), 30)
        G.nguon(img, G.NGUON["pata_doc.jpg"], aB)
        G.ghi_chu(img, "Ảnh minh họa", aB)
    # C · mặt cắt lá
    aC = E(u, T_LA, T_LA + .35)
    if aC > 0:
        G.nen(img, hz=.18, warm=.3, dim=.35)
        with vector_layer(img) as d:
            d.rect("000000", 0, 0, 1080, 1920, .25 * aC)
            la_cat(d, u, aC)
        G.tag(img, "LÔNG MỊN", 330, 560, aC * E(u, 8.1, 8.4), 34, nen_c="2a4a1a")
        G.tag(img, "LỚP SÁP", 760, 560, aC * E(u, 9.3, 9.6), 34, nen_c="1a3a5a")
        G.nho(img, "nước trong lá", 540, 1030, aC * E(u, 7.4, 7.8), 28)
        G.tieu_de(img, "[GIỮ CHẶT] TỪNG GIỌT NƯỚC", u, 10.75, D, y=300)
        G.ghi_chu(img, "Mặt cắt lá, sơ đồ minh họa", aC)
    G.cap(img, u, PD4)
