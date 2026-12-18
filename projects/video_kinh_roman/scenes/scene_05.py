from .helpers_b import (
    G,
    NGUON_LEAVITT,
    PD5,
    _nhip,
    add_glow,
    blit,
    chan_dung,
    circle,
    line,
    lk,
    np,
    out_back,
    out_cubic,
    polyline,
    seg,
    smooth,
)


def khung5(img, add, u, D):
    t2, t3, t5, t7, t8 = PD5[2][1], PD5[3][1], PD5[5][1], PD5[7][1], PD5[8][1]
    cam0 = lk((0, 0, 12), (0, 0, 0), 40)
    m, s3 = G.scene(cam0)
    m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=0.6)
    G.flush(img, m, s3)
    if u < t2 + 0.4:
        a = 1 - smooth(seg(u, t2 - 0.1, t2 + 0.35))
        k = out_back(seg(u, 0.1, 0.7)) if u < 0.7 else 1.0
        blit(img, chan_dung(), 540, 755, a * seg(u, 0.1, 0.3), (0.74 + 0.012 * u) * max(0.05, k))
        G.nguon(img, NGUON_LEAVITT, a * seg(u, 0.1, 0.4))
        G.chu(img, "Henrietta Leavitt, [1912]", u, 0.4, t2 + 0.1, y=330, size=56)
    kp = smooth(seg(u, t7 - 0.1, t7 + 0.6))                 # chuyển sang đồ thị
    if u > t2 - 0.1 and kp < 1:
        a = smooth(seg(u, t2 - 0.1, t2 + 0.4)) * (1 - kp)
        hai = smooth(seg(u, t5 - 0.3, t5 + 0.5))            # từ một sao sang hai sao để so
        PA, PB = 1.15, 2.9                                  # nhịp tua nhanh: sao yếu nhanh, sao sáng chậm
        cam = lk((0, 0, 13.5), (0, 0, 0), 40)
        m, s3 = G.scene(cam)
        fA, fB = _nhip(u - t3, PA), _nhip(u - t3, PB)
        xB = 1.45 * hai
        rB = 0.92 * (0.86 + 0.26 * fB)
        G.ngoi_sao(m, s3, add, (xB, 1.45, 0), rB, G.C_CEP, (0.30 + 0.85 * fB) * a + 0.02, 1.0)
        if hai > 0.02:
            G.ngoi_sao(m, s3, add, (-1.65, 1.45, 0), 0.46 * hai * (0.86 + 0.26 * fA), G.C_CEP,
                       (0.18 + 0.45 * fA) * a + 0.02, 0.8)
        G.flush(img, m, s3)
        if u < t5:
            G.chu(img, "Sao [Cepheid]", u, t2 + 0.4, t3 + 0.2, y=380, size=84)
        # đường sáng theo thời gian dưới mỗi sao
        def song(xc, rong, P, cao, t0):
            if u < t0:
                return
            y0 = 1080
            q = seg(u, t0, t0 + 0.4) * a
            line(img, (xc - rong / 2, y0), (xc + rong / 2, y0), (0.7, 0.76, 0.88), 3, 0.7 * q)
            ts = np.linspace(u - 4.2, u, 90)
            pts = [(xc - rong / 2 + rong * i / 89, y0 - 12 - cao * _nhip(t - t3, P)) for i, t in enumerate(ts)]
            polyline(img, pts, G.C_DO, 6, q)
            add_glow(add, *pts[-1], 60, (0.8 * q, 0.66 * q, 0.22 * q))
        if hai < 0.5:
            song(540, 620, PB, 170, t3 + 0.1)
        else:
            song(800, 390, PB, 190, t5)
            song(270, 390, PA, 95, t5)
        G.chu(img, "Yếu hơn: [nhịp nhanh]", u, t5 + 0.6, t7, y=420, size=42, x=275, width=420)
        G.chu(img, "Sáng hơn: [nhịp chậm]", u, t5 + 0.9, t7, y=420, size=42, x=795, width=420)
        G.ghi_chu(img, "Tua nhanh: nhịp thật kéo dài nhiều ngày", u, t3, t7, y=1540)
    if t2 + 0.3 < u < t5:
        G.chu(img, "Ngôi sao [biết thở]", u, t3 + 0.2, t5, y=380, size=84)
    if kp > 0:
        x0, y0, x1, y1 = 190, 1010, 930, 480
        line(img, (x0, y0), (x1 + 20, y0), (0.85, 0.89, 0.97), 5, kp)
        line(img, (x0, y0), (x0, y1 - 20), (0.85, 0.89, 0.97), 5, kp)
        kd = out_cubic(seg(u, t7 + 1.6, t7 + 2.4))
        pA, pB = np.array([x0 + 40, y0 - 60]), np.array([x1 - 20, y1 + 30])
        if kd > 0:
            line(img, tuple(pA), tuple(pA + (pB - pA) * kd), (0.5, 0.85, 1.0), 7, 0.9)
        for i in range(25):                                 # 25 sao, như bài báo năm 1912 (vị trí minh hoạ)
            q = out_back(seg(u, t7 + 0.2 + 0.05 * i, t7 + 0.55 + 0.05 * i))
            if q <= 0:
                continue
            f = (i + 0.5) / 25 + 0.02 * (G.hsh(i, 5) - 0.5)
            p = pA + (pB - pA) * f + np.array([0, 46 * (G.hsh(i, 6) - 0.5)])
            circle(img, tuple(p), 11 * q, G.C_CEP)
            add_glow(add, *p, 60 * q, (0.45, 0.34, 0.10))
        G.chu(img, "Sáng thật", u, t7 + 0.1, y=425, size=40, x=270, width=420)
        G.chu(img, "Nhịp chậm dần", u, t7 + 0.1, y=1058, size=40, x=760, width=500)
        G.chu(img, "Đo nhịp, [biết độ sáng thật]", u, t7 + 0.3, t8, y=325, size=52)
        G.chu(img, "Độ sáng thật, [ra khoảng cách]", u, t8, y=325, size=46)
        G.ghi_chu(img, "Đồ thị minh hoạ quy luật Leavitt", u, t7 + 0.2, y=1540)
    G.phu_de_khung(img, u, PD5)
