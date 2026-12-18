from .helpers_a import (
    G,
    N_KSL,
    N_NTSB,
    PD1,
    RECT,
    impact_shake,
    seg,
    t,
)


def khung1(img, add, u, D):
    """Toàn cảnh thật."""
    b = [-0.4, t(PD1, 3), t(PD1, 5), t(PD1, 9), D + 0.5]
    a0 = G.clip(img, "phong_khach", u, b[0], b[1] + 0.3, toc=0.75, zoom=(1.0, 1.06))
    a1 = G.clip(img, "bep_chay", u, b[1], b[2] + 0.3, toc=0.75, zoom=(1.02, 1.08))
    a2 = G.clip(img, "xe_chay", u, b[2], b[3] + 0.3, toc=0.45, zoom=(1.0, 1.08))
    a3 = G.anh(img, "pin_chay_ntsb.jpg", u, b[3], b[4], cx=0.5, cy=0.5, z=(0.96, 1.08))
    for tb in b[1:4]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.18 * k)
    G.toi_duoi(img, 1.0)
    G.nguon(img, N_KSL, max(a0, a1, a2))
    G.nguon(img, N_NTSB, a3)
    G.chu_tren(img, "9/10, TP.HCM:", u, t(PD1, 0), t(PD1, 5), y=360, size=70)
    G.chu_tren(img, "[nghi do sạc xe điện]", u, t(PD1, 3), t(PD1, 5), y=460, size=74, width=1000)
    G.chu_tren(img, "Hải Phòng: [bé 16 tháng]", u, t(PD1, 5), t(PD1, 9), y=380, size=66, width=1040)
    G.chu_tren(img, "tử vong", u, t(PD1, 6) + 0.3, t(PD1, 9), y=480, size=64)
    G.chu_tren(img, "vì sao [1 cục pin]", u, t(PD1, 9), None, y=380, size=92, width=1000)
    G.chu_tren(img, "thiêu rụi cả nhà?", u, t(PD1, 10), None, y=490, size=70, width=1000)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, t(PD1, 2) + 0.4, 4.0)
