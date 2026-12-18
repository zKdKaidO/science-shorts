"""Khung 5 · Những hạt ngủ lâu nhất: ảnh hoa trong sương → sơ đồ nơi nở hoa mới → dòng thời gian lùi về 1997 → nhặt hạt, kệ ngân hàng hạt giống."""
from functools import lru_cache

import numpy as np

from core.hoat_hinh import out_back, out_cubic, seg
from .. import visuals as G
from ..visuals import E, FLOWER, GOLD, SEED, SNOW, vector_layer

D5 = 17.11
PD5 = G.cum(D5, [
    ("Lạ nhất là năm nay,", 0.0),
    ("hoa nở cả ở những chỗ", 1.1),
    ("[chưa từng thấy bao giờ].", 2.9),
    ("Nghĩa là có những hạt", 4.7),
    ("đã [ngủ vùi] ở đó", 5.95),
    ("từ [trước năm 1997],", 7.25),
    ("khi người ta bắt đầu", 8.4),
    ("[theo dõi kĩ] hiện tượng này.", 9.9),
    ("Các nhà khoa học đang vội [nhặt hạt]", 12.05),
    ("mang đi [cất giữ],", 14.22),
    ("trước khi [hoa tàn mất].", 15.14),
])
T_MAP, T_TL, T_KHO = 1.6, 4.6, 11.9


@lru_cache(maxsize=1)
def diem():
    rng = np.random.default_rng(21)
    cu = np.column_stack([rng.normal(470, 150, 46), rng.normal(900, 230, 46)])
    moi = np.array([(780, 620), (840, 760), (250, 560), (300, 1180), (760, 1150), (880, 980), (180, 860)], float)
    return cu, moi


def lo(d, x, y, day, a=1., nhan=None):
    """Lọ thủy tinh đựng hạt, day ∈ [0,1] mức hạt."""
    if a <= 0:
        return
    w, h = 110, 150
    d.rect("ffffff", x - w / 2, y - h / 2, w, h, .12 * a)
    if day > 0:
        hh = (h - 16) * day
        d.rect("b07a44/6a3e1a", x - w / 2 + 6, y + h / 2 - 8 - hh, w - 12, hh, .95 * a, k=4)
    d.line("f4fbff", 4, (x - w / 2, y - h / 2 + 10), (x - w / 2, y + h / 2), (x + w / 2, y + h / 2), (x + w / 2, y - h / 2 + 10), a=.9 * a)
    d.rect("c9b28a/8a7450", x - w / 2 - 4, y - h / 2 - 14, w + 8, 24, a, k=0)
    d.rect("fff6e6", x - 30, y - 4, 60, 30, .85 * a)


def khung5(img, add, u, D):
    # A · ảnh hoa thật trong sương
    aA = 1 - E(u, T_MAP, T_MAP + .35)
    if aA > 0:
        G.anh_doc(img, "suong_mu_doc.jpg", u, 0, T_MAP + .35, aA, 1.0, 1.1, dy=-40)
        G.toi(img, bot=1., top=.4, vig=.3)
        G.nguon_anh(img, "suong_mu_doc.jpg", aA)
    # B · sơ đồ: chấm trắng = nơi từng nở hoa, chấm tím = nơi mới năm nay
    aB = E(u, T_MAP, T_MAP + .35) * (1 - E(u, T_TL, T_TL + .4))
    if aB > 0:
        G.phu(img, G.anh("ve_tinh_sau_doc.jpg", mo=3), 540, 960, 1.05, aB)
        with vector_layer(img) as d:
            d.rect("000000", 0, 0, 1080, 1920, .45 * aB)
            cu, moi = diem()
            G.dots(d, "f4efe6", cu[:, 0], cu[:, 1], 9, .8 * aB * E(u, 1.9, 2.3))
            for i, (x, y) in enumerate(moi):
                p = out_back(seg(u, 2.9 + .12 * i, 3.3 + .12 * i))
                if p > 0:
                    G.halo(d, x, y, 60 * p, FLOWER, .5 * aB)
                    d.oval("ff9ae0/" + FLOWER, x, y, 15 * p, a=aB, k=2)
        G.tag(img, "Nơi từng thấy hoa", 300, 1240, aB * E(u, 2.0, 2.3), 26)
        G.tag(img, "Năm nay: nơi mới", 780, 1240, aB * E(u, 3.1, 3.4), 26, nen_c="5a1640")
        G.tieu_de(img, "NƠI [CHƯA TỪNG] CÓ HOA", u, 2.9, T_TL)
        G.ghi_chu(img, "Sơ đồ minh họa, vị trí không theo dữ liệu thật", aB)
    # C · dòng thời gian lùi về 1997, hạt ngủ suốt quãng đó
    aC = E(u, T_TL, T_TL + .4) * (1 - E(u, T_KHO, T_KHO + .4))
    if aC > 0:
        G.nen(img, hz=.66, dim=.3)
        x97, x26, yl = 170., 910., 820.
        lui = out_cubic(seg(u, 7.2, 8.3))
        xm = x26 + (x97 - x26) * lui
        with vector_layer(img) as d:
            d.line(SNOW, 6, (x97 - 60, yl), (x26 + 60, yl), a=aC)
            for x in (x97, x26):
                d.oval(SNOW, x, yl, 12, a=aC)
            d.line(GOLD, 10, (xm, yl), (x26, yl), a=aC * E(u, 7.2, 7.4))
            G.halo(d, xm, yl, 50, GOLD, .5 * aC)
            d.oval(GOLD, xm, yl, 18, a=aC)
            # mặt đất và hạt ngủ dưới dòng thời gian
            d.rect("b97c45/6a4020", 0, 1000, 1080, 300, aC, k=0)
            G.hat(d, 540, 1110, 1.6, aC, .4)
        G.chu(img, "1997", x97, yl - 70, 56, GOLD, aC * E(u, 7.6, 8.0))
        G.chu(img, "2026", x26, yl - 70, 56, SNOW, aC * E(u, 4.9, 5.2))
        G.zzz(img, 570, 1080, u, aC * E(u, 5.9, 6.3))
        G.tag(img, "Ngủ vùi suốt từ đó", 540, 1220, aC * E(u, 6.0, 6.4), 28)
        G.tieu_de(img, "NGỦ TỪ [TRƯỚC 1997]", u, 7.25, T_KHO, y=330)
        G.tag(img, "Năm người ta bắt đầu theo dõi kĩ", 380, yl + 80, aC * E(u, 9.9, 10.3), 26, nen_c="3a2a10")
        G.ghi_chu(img, "Hình minh họa", aC)
    # D · nhặt hạt, lọ hạt lên kệ ngân hàng hạt giống
    aD = E(u, T_KHO, T_KHO + .4)
    if aD > 0:
        G.anh_doc(img, "nolana_doc.jpg", u, T_KHO, D, aD * .9, 1.05, 1.12)
        with vector_layer(img) as d:
            d.rect("1a1208", 0, 0, 1080, 1920, .55 * aD)
            # hạt rơi vào một lọ ở giữa
            lo_a = aD * (1 - E(u, 14.1, 14.5)) * E(u, 12.2, 12.5)
            lo(d, 540, 900, .1 + .6 * E(u, 13.2, 14.0), lo_a)
            for k in range(7):
                q = seg(u, 12.6 + .12 * k, 13.2 + .12 * k)
                if 0 < q < 1:
                    G.hat(d, 500 + 14 * k, 560 + 330 * q ** 2, .6, lo_a, k)
            # kệ ngân hàng hạt giống
            ke = E(u, 14.1, 14.5)
            if ke > 0:
                for r in range(2):
                    yk = 680 + 260 * r
                    d.rect("a07850/5a3a20", 120, yk + 80, 840, 22, aD * ke, k=0)
                    for c in range(5):
                        q = out_back(seg(u, 14.3 + .12 * (5 * r + c), 14.7 + .12 * (5 * r + c)))
                        if q > 0:
                            lo(d, 210 + 165 * c, yk + 4 - 30 * (1 - q), .4 + .5 * ((c * 7 + r * 3) % 5) / 4, aD * ke * min(1., q))
        G.tieu_de(img, "[NGÂN HÀNG] HẠT GIỐNG", u, 14.25, D, y=330)
        G.nguon(img, G.NGUON["nolana_doc.jpg"], aD)
        G.ghi_chu(img, "Nền: ảnh minh họa. Hạt và kệ: hình vẽ", aD)
    G.cap(img, u, PD5)
