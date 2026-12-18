"""Khung 1 · Nơi khô nhất lại nở hoa: ảnh ISS → cặp ảnh Landsat trước/sau → thảm hoa thật."""
from core.hoat_hinh import out_cubic, seg
from .. import visuals as G
from ..visuals import E, FLOWER, GOLD, SNOW, vector_layer

D1 = 10.01
PD1 = G.cum(D1, [
    ("Đây là [Atacama],", 0.0),
    ("sa mạc [khô nhất thế giới].", 1.02),
    ("Vậy mà năm nay,", 2.85),
    ("cả vùng đất cằn cỗi này", 3.84),
    ("bỗng [phủ kín hoa].", 5.2),
    ("[Hoa từ đâu ra],", 6.58),
    ("ở nơi cả năm [chẳng mấy khi có mưa]?", 7.6),
])
T_B, T_C = 2.75, 6.35
CARD_Y = 760
CARD_K = .70


def khung1(img, add, u, D):
    # A · ảnh ISS: sa mạc ven biển, phóng chậm
    aA = 1 - E(u, T_B, T_B + .4)
    if aA > 0:
        G.anh_doc(img, "iss_doc.jpg", u, 0, T_B + .4, aA, 1.18, 1.0)
    # B · Landsat 14/9 → 24/10, nền là ảnh Landsat lớn mờ
    aB = E(u, T_B, T_B + .4) * (1 - E(u, T_C, T_C + .4))
    if aB > 0:
        G.phu(img, G.anh("ve_tinh_truoc_doc.jpg", mo=14), 540, 960, 1.05, aB)
        with vector_layer(img) as d:
            d.rect("000000", 0, 0, 1080, 1920, .35 * aB)
        truoc, sau = G.anh("the_truoc.jpg"), G.anh("the_sau.jpg")
        k = CARD_K * (1.0 + .05 * E(u, T_B, T_C))
        w = truoc.width * k
        h = truoc.height * k
        p = out_cubic(seg(u, 4.3, 5.9))          # thanh trượt quét từ trái sang phải
        G.phu(img, truoc, 540, CARD_Y, k, aB)
        if p > 0:
            # phủ ảnh sau theo dải từ mép trái tới vị trí thanh trượt
            x0 = 540 - w / 2
            cut = int(sau.width * p)
            if cut > 2:
                part = sau.crop((0, 0, cut, sau.height))
                G.phu(img, part, x0 + cut * k / 2, CARD_Y, k, aB)
            xs = x0 + w * p
            with vector_layer(img) as d:
                d.line(SNOW, 6, (xs, CARD_Y - h / 2), (xs, CARD_Y + h / 2), a=aB * (1 - E(u, 5.9, 6.2)))
                d.oval(SNOW, xs, CARD_Y, 20, a=aB * (1 - E(u, 5.9, 6.2)))
        with vector_layer(img) as d:
            G.khung_anh(d, 540, CARD_Y, w, h, SNOW, .9 * aB, 4)
            # khoanh vùng sườn đồi ngả tím (nhãn Cistanthe gốc nằm ở đây)
            q = out_cubic(seg(u, 5.6, 6.0))
            cx, cy = 540 - w / 2 + .67 * w, CARD_Y - h / 2 + .50 * h
            G.vong(d, cx, cy, 120 * (1.6 - .6 * q), GOLD, 5, aB * q)
        G.tag(img, "14/9/2026", 540 - w / 2 + 120, CARD_Y - h / 2 - 40, aB * E(u, 3.0, 3.3) * (1 - E(u, 4.8, 5.1)), 28)
        G.tag(img, "24/10/2026", 540 + w / 2 - 130, CARD_Y - h / 2 - 40, aB * E(u, 5.4, 5.7), 28)
        G.tag(img, "Sườn đồi ngả tím: hoa", 540, CARD_Y + h / 2 + 46, aB * E(u, 5.8, 6.1), 30, nen_c="5a1640")
        G.nguon(img, G.NGUON_LANDSAT, aB)
        G.ghi_chu(img, "Gần Copiapó, Chile", aB)
    # C · thảm hoa thật
    aC = E(u, T_C, T_C + .4)
    if aC > 0:
        G.anh_doc(img, "tham_hong_doc.jpg", u, T_C, D, aC, 1.0, 1.14, dy=40)
    G.toi(img, bot=1., top=.7 * max(aA, aC), vig=.3)
    if aA > 0:
        G.tieu_de(img, "SA MẠC [KHÔ NHẤT] THẾ GIỚI", u, 1.0, T_B - .1)
        G.tag(img, "Atacama, Chile", 540, 500, aA * E(u, .3, .6), 30)
        G.nguon(img, G.NGUON_ISS, aA)
        G.ghi_chu(img, "Khô nhất ngoài vùng cực", aA * E(u, 1.2, 1.5))
    if aB > 0:
        G.tieu_de(img, "BỖNG [PHỦ KÍN HOA]", u, 5.2, T_C - .05)
    if aC > 0:
        G.tieu_de(img, "HOA [TỪ ĐÂU RA]?", u, 6.6, D)
        G.nguon_anh(img, "tham_hong_doc.jpg", aC)
    G.cap(img, u, PD1)
