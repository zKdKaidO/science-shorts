from .helpers_a import (
    G,
    N_BEP,
    N_HN,
    N_HONG,
    N_SUONG,
    N_TTO,
    PD1,
    RECT,
    impact_shake,
    seg,
    t,
)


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
