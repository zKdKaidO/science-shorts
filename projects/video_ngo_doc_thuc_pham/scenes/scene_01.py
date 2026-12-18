from .helpers_a import (
    G,
    N_CHO,
    N_COM,
    N_HUE,
    N_TC,
    PD1,
    RECT,
    impact_shake,
    seg,
    smooth,
    t,
)


def khung1(img, add, u, D):
    b = [-0.4, t(PD1, 3), t(PD1, 5), t(PD1, 7), t(PD1, 8), D + 0.5]
    a0 = G.anh(img, "cho_thuc_an.jpg", u, b[0], b[1] + 0.3, cx=0.5, cy=0.45, z=(0.96, 1.08))
    a1 = G.anh(img, "tu_cau.jpg", u, b[1], b[2] + 0.3, cx=0.5, cy=0.5, z=(1.0, 1.12))
    a2 = G.anh(img, "quan_hue.jpg", u, b[2], b[3] + 0.3, cx=0.5, cy=0.5, z=(1.08, 0.96))
    a3 = G.anh(img, "com_hop.jpg", u, b[3], b[5], cx=0.5, cy=0.5, z=(0.96, 1.1))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_CHO), (a1, N_TC), (a2, N_HUE), (a3, N_COM)]:
        G.nguon(img, n, a)
    G.chu_tren(img, "10 tháng 2026", u, 0.2, t(PD1, 3), y=330, size=58, width=1040)
    v = 3956 * smooth(seg(u, t(PD1, 1), t(PD1, 1) + 1.4))
    G.dem_so(img, u, t(PD1, 1), round(v), 5, "", "người", 430, size=86, t1=t(PD1, 3))
    G.chu_tren(img, "ngộ độc thực phẩm", u, t(PD1, 2), t(PD1, 3), y=530, size=58, width=1040)
    G.chu_tren(img, "[tăng 182%]", u, t(PD1, 3), t(PD1, 5), y=380, size=120, width=1040)
    G.chu_tren(img, "[14 người] tử vong", u, t(PD1, 4), t(PD1, 5), y=520, size=66, width=1040)
    G.chu_tren(img, "bếp tập thể", u, t(PD1, 5), t(PD1, 7), y=360, size=76, width=1040)
    G.chu_tren(img, "[thức ăn đường phố]", u, t(PD1, 6), t(PD1, 7), y=460, size=72, width=1040)
    G.chu_tren(img, "trong hộp cơm", u, t(PD1, 7), None, y=360, size=80, width=1040)
    G.chu_tren(img, "[có gì]?", u, t(PD1, 8), None, y=470, size=96, width=1040)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 3), 5.0)
