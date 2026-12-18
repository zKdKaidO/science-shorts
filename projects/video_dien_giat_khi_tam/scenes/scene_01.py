from .helpers_a import (
    G,
    N_BM,
    N_NT,
    N_TD,
    N_VS,
    PD1,
    RECT,
    impact_shake,
    seg,
    t,
)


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
