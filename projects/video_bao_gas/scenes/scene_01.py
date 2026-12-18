from .helpers_a import (
    G,
    N_AN_DO,
    N_DIEN_CAT,
    N_KAZAN,
    N_NGA,
    N_TBILISI,
    PD1,
    RECT,
    impact_shake,
    seg,
    t,
)


def khung1(img, add, u, D):
    """Toàn cảnh thật (ảnh/video có giấy phép), không có cảnh code."""
    tH = t(PD1, 5)
    tQ = t(PD1, 7)
    b = [-0.4, 4.6, tH, tH + 2.3, tQ + 0.2, D + 0.5]                  # mốc đổi cảnh
    a0 = G.clip(img, "no_an_do", u, b[0], b[1] + 0.3, toc=1.0, zoom=(1.0, 1.07))
    a1 = G.anh(img, "no_kazan.jpg", u, b[1], b[2] + 0.3, cx=0.62, cy=0.5, z=(0.95, 1.08), pan=(-90, 0))
    a2 = G.anh(img, "no_nga_chung_cu.jpg", u, b[2], b[3] + 0.3, cx=0.42, cy=0.5, z=(1.06, 0.95), pan=(60, 0))
    a3 = G.anh(img, "no_tbilisi.jpg", u, b[3], b[4] + 0.3, cx=0.5, cy=0.55, z=(0.95, 1.07), pan=(0, -60))
    a4 = G.anh(img, "no_quan_an_trung_quoc.jpg", u, b[4], b[5], cx=0.55, cy=0.55, z=(1.05, 0.93), pan=(-70, 0))
    # nháy trắng nhẹ khi đổi cảnh, như rung máy
    for tb in b[1:5]:
        k = 1 - seg(u, tb, tb + 0.18)
        if 0 < k < 1:
            img.put(RECT, 540, 960, 540, 960, (1, 1, 1), 0.22 * k)
    G.toi_duoi(img, 1.0)
    for a, n in [(a0, N_AN_DO), (a1, N_KAZAN), (a2, N_NGA), (a3, N_TBILISI), (a4, N_DIEN_CAT)]:
        G.nguon(img, n, a)

    # chữ lớn phía trên
    G.chu_tren(img, "[3 vụ nổ] trong 3 tuần", u, t(PD1, 0), t(PD1, 1) + 0.1, y=380)
    for i, txt in enumerate(["13/11 TP.HCM: [2 người chết]", "24/11 Hà Nội: [7 người chết]",
                             "5/12 TP.HCM: [5 người bị thương]"]):
        G.chu_tren(img, txt, u, t(PD1, 1) + 0.55 * i, tH, y=330 + 82 * i, size=52, width=1000)
    G.chu_tren(img, "Hà Nội: [7 người chết]", u, tH, tQ, y=400, size=92)
    G.chu_tren(img, "[vì sao?]", u, tQ, None, y=400, size=120)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, 1.4, 7.0)
