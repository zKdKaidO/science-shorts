from .helpers_b import (
    BAC,
    G,
    NGUON_TIENNU,
    PD6,
    cam_path,
    lk,
    math,
    np,
    seg,
    smooth,
)


def khung6(img, add, u, D):
    t1, t2, t3, t4, t5, t6 = (PD6[i][1] for i in range(1, 7))
    a1 = G.anh(img, "tien_nu.jpg", u, -1, t3 + 0.25, cx=0.50, cy=0.50, crop=0.56, z=(0.92, 1.16), f=0.4)
    G.toi_duoi(img, a1)
    G.nguon(img, NGUON_TIENNU, a1)
    G.chu(img, "Tiên Nữ: [thiên hà khác]", u, t2, t3 + 0.1, y=390, size=60)
    if u > t3 - 0.15:
        k = smooth(seg(u, t3 - 0.15, t3 + 0.35))
        cam = cam_path(u, [(t3 - 0.15, lk((1.4, 2.0, 9.4), (0.0, 0.6, -0.8), 42, -200)),
                           (t5, lk((-0.6, 1.8, 9.0), (0.0, 0.6, -0.8), 42, -200)),
                           (t6 + 0.2, lk((-0.8, 2.6, 14.5), (0.1, 2.0, -5.0), 44, -170)),
                           (D, lk((0.8, 2.6, 18.5), (0.1, 3.3, -9.0), 46, -190))])
        m, s3 = G.scene(cam, 300, 900)
        m.draw(G.stars_mesh(700, 260.0), color=(1, 1, 1), glow=1.0, alpha=k)
        G.flush(img, m, s3)
        _, s4 = G.scene(cam, 300, 900)
        P = [np.array(b) for b in BAC]
        s4.glow(add, P[0], 0.9, (0.25 * k, 0.55 * k, 0.95 * k))
        s4.glow(add, P[0], 0.35, (0.5 * k, 0.5 * k, 0.5 * k))
        G.ve_thien_ha(add, cam, G.thien_ha_meo(), P[1], 1.05, quay=0.5 + 0.03 * u, nghieng=0.9, a=1.8 * k)
        p1 = smooth(seg(u, t3 + 0.1, t3 + 1.2))
        s4.strip([P[0] + (P[1] - P[0]) * j / 24 * p1 for j in range(25)], G.C_DO, px=6, a=k)
        for j in range(1, 10):                                   # vạch thước trên đoạn đầu
            if p1 > j / 10:
                c = P[0] + (P[1] - P[0]) * j / 10
                s4.line(c - np.array([0, 0.09, 0]), c + np.array([0, 0.09, 0]), G.C_DO, px=4, a=k)
        for i in range(2, 6):                                    # các bậc xa hơn sáng lên lần lượt
            q = smooth(seg(u, t5 + 0.2 + 0.75 * (i - 2), t5 + 0.9 + 0.75 * (i - 2)))
            if q <= 0:
                continue
            s4.strip([P[i - 1] + (P[i] - P[i - 1]) * j / 16 * q for j in range(17)], G.C_DO, px=5, a=0.85)
            G.ve_thien_ha(add, cam, G.thien_ha_xoan(1000, 2, 10 + i, 3.0), P[i], 0.85 + 0.30 * i, quay=0.7 * i + 0.04 * u,
                          nghieng=0.5 + 0.35 * (i % 3), a=q * 3.4)
        s4.flush(img)
        if u > t5:                                               # nháy sáng ở cái mốc
            n = 0.5 + 0.5 * math.sin(7 * (u - t5))
            s4.glow(add, P[1], 2.6, tuple(0.28 * n * c for c in G.C_DO))
        G.nhan(img, cam, P[0], "Trái Đất", u, t3 + 0.2, t5 + 0.6, dy=70, size=40)
        G.nhan(img, cam, P[1], "Đám Mây Magellan Lớn", u, t3 + 0.6, t5 + 0.4, dx=-370, dy=-60, size=40)
        G.nhan(img, cam, P[1], "Cái mốc", u, t5 + 0.4, t6 + 0.9, dy=-110, size=48)
        G.chu(img, "Sai số [khoảng 1%]", u, t4 + 0.5, t5 + 0.1, y=390, size=88)
        G.chu(img, "Thang đo [vũ trụ]", u, t5 + 0.5, y=330, size=76)
        G.ghi_chu(img, "Hình mô phỏng, không đúng tỉ lệ", u, t3 + 0.2, y=1560)
    G.phu_de_khung(img, u, PD6)
