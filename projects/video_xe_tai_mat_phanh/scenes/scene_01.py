from .helpers_a import (
    G,
    N_FLY,
    N_HV,
    N_MPL,
    PD1,
    RECT,
    impact_shake,
    seg,
    t,
)


def khung1(img, add, u, D):
    b = [-0.4, t(PD1, 2), t(PD1, 4), t(PD1, 8), D + 0.5]
    a0 = G.anh(img, "flycam_ma_pi_leng.png", u, b[0], b[1] + 0.3, cx=0.42, cy=0.5, z=(1.0, 1.1))
    a1 = G.anh(img, "ma_pi_leng.jpg", u, b[1], b[2] + 0.3, cx=0.55, cy=0.5, z=(0.96, 1.08), pan=(-60, 0))
    a2 = G.anh(img, "hai_van_duong.jpg", u, b[2], b[3] + 0.3, cx=0.55, cy=0.5, z=(1.08, 0.96))
    a3 = G.anh(img, "hai_van_suong.jpg", u, b[3], b[4], cx=0.5, cy=0.5, z=(0.95, 1.07))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_FLY), (a1, N_MPL), (a2, N_HV), (a3, N_HV)]:
        G.nguon(img, n, a)
    G.chu_tren(img, "1/11, Lào Cai:", u, t(PD1, 0), t(PD1, 4), y=360, size=70)
    G.chu_tren(img, "xe khách [nghi mất phanh]", u, t(PD1, 1), t(PD1, 4), y=460, size=66, width=1040)
    G.chu_tren(img, "1/2, đèo Đá Trắng:", u, t(PD1, 4), t(PD1, 8), y=360, size=70)
    G.chu_tren(img, "[đâm vào vách núi]", u, t(PD1, 7), t(PD1, 8), y=460, size=70, width=1040)
    G.chu_tren(img, "vì sao phanh [không ăn]?", u, t(PD1, 8), None, y=400, size=72, width=1040)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 7) + 0.3, 5.0)
