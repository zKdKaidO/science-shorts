from .helpers_b import (
    A_MINH_HOA,
    G,
    PD6,
    V_NASA,
    line,
    out_cubic,
    phu_de,
    phu_de_in,
    seg,
    smooth,
)


def khung6(img, add, u, D):
    a1 = G.clip(img, "nhin_xuong", u, -0.5, 3.9, toc=0.6, zoom=(1.0, 1.05))
    a2 = G.anh(img, "odyssey_ham_khi_quyen.jpg", u, 3.6, 6.9, cx=0.5, cy=0.5, crop=0.62, z=(0.93, 1.03))
    a3 = G.anh(img, "phong_tau_2001.jpg", u, 6.6, 12.8, cx=0.5, cy=0.45, crop=1.0, z=(0.92, 1.0), pan=(0, -60))
    a4 = G.chan_troi(img, u, 12.5, D + 0.6)
    G.toi_duoi(img, max(a1, a2, a3, 0.7 * a4))
    G.nguon(img, V_NASA, a1)
    G.nguon(img, A_MINH_HOA, a2)
    G.nguon(img, "Ảnh: NASA", a3)
    G.nguon(img, V_NASA, a4)
    # trục thời gian 2001 → 2004 → 2026 (khi nói về nhiệm vụ chính)
    if 6.8 < u < 12.6:
        a = smooth(seg(u, 6.8, 7.3)) * (1 - smooth(seg(u, 12.2, 12.6)))
        x0, x1, y = 130, 950, 560
        def X(yr):
            return x0 + (x1 - x0) * (yr - 2001) / 25.0
        line(img, (x0, y), (x1, y), (0.9, 0.9, 0.95), 6, 0.5 * a)
        p1 = out_cubic(seg(u, 7.4, 8.4))
        line(img, (x0, y), (x0 + (X(2004) - x0) * p1, y), (1.0, 0.84, 0.05), 16, a)
        p2 = out_cubic(seg(u, 9.6, 11.4))
        if p2 > 0:
            line(img, (X(2004), y), (X(2004) + (x1 - X(2004)) * p2, y), (0.35, 0.95, 0.85), 16, a)
        for yr, t0, dy in ((2001, 7.2, 60), (2004, 8.2, -60), (2026, 11.2, 60)):
            phu_de_in(img, phu_de(str(yr), 44), X(yr), y + dy, u, t0, None, a=a)
        phu_de_in(img, phu_de("dự kiến [2,5 năm]", 64), 540, 420, u, 8.0, 9.6, a=a)
        phu_de_in(img, phu_de("đã làm [25 năm]", 80), 540, 420, u, 9.6, None, a=a)
    if u > 13.2:
        phu_de_in(img, phu_de("cảm ơn, [Odyssey]", 96), 540, 470, u, 13.4)
    G.phu_de_khung(img, u, PD6)
