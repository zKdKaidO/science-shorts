from .helpers_a import (
    G,
    PD3,
    Ry,
    S,
    T,
    _khi_quyen,
    _sang_cap,
    add_glow,
    cam_path,
    khoanh,
    line,
    lk,
    math,
    np,
    polyline,
    seg,
    smooth,
)


def khung3(img, add, u, D):
    tb, tc, td = PD3[2][1], PD3[3][1], PD3[4][1]
    if u < tc + 0.4:
        a = 1 - smooth(seg(u, tc - 0.05, tc + 0.35))
        cam = lk((0, 0, 12), (0, 0, 0), 40)
        m, s3 = G.scene(cam)
        m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=0.7 * a)
        G.flush(img, m, s3)
        ra = smooth(seg(u, tb - 0.2, tb + 0.2))     # rời khí quyển: cảnh mặt đất tắt hẳn rồi mới thấy kính ngoài vũ trụ
        if ra < 1:
            _khi_quyen(img, add, u, a * (1 - ra))
        k = smooth(seg(u, tb + 0.2, tb + 0.6)) * a
        if k > 0:                                   # ngoài vũ trụ: sao sáng đều, tia thẳng tới kính Roman
            cam2 = cam.__class__(target=(0, 0, 0), yaw=0.5, pitch=0.1, dist=13.5, fov=38)
            m2, s2 = G.scene(cam2)
            X = T((0, 0.85 - 0.5 * (1 - k), 0)) @ Ry(0.5 + 0.12 * (u - tb)) @ S(0.70)
            G.ve_kinh(m2, X, k)
            G.flush(img, m2, s2)
            add_glow(add, 540, 450, 220, (0.8 * k, 0.78 * k, 0.65 * k))
            add_glow(add, 540, 450, 70, (k, k, k))
            line(img, (540, 470), (540, 645), (1.0, 0.92, 0.65), 5, 0.9 * k)
        G.chu(img, "Lấp lánh: [do không khí]", u, PD3[1][1], tb, y=330, size=62)
        G.chu(img, "Ngoài vũ trụ: [sáng đều]", u, tb + 0.1, tc, y=330, size=62)
    a2 = G.clip(img, "nhap_nhay", u, tc, td + 0.3, toc=3.4, zoom=(1.05, 1.18), f=0.3)
    G.toi_duoi(img, a2)
    if a2 > 0:
        k = 1.05 + 0.13 * seg(u, tc, td + 0.3)
        khoanh(img, 541, 960 - 10 * k, 98, u, tc + 0.4, td)
        G.ghi_chu(img, "Sao biến quang thật, tua nhanh", u, tc + 0.1, td + 0.2)
    G.nguon(img, G.NGUON_ROMAN, a2)
    if u > td:
        a = smooth(seg(u, td, td + 0.4))
        cam = cam_path(u, [(td, lk((0, 5.2, 13.5), (0, 0, 0), 40, -260)), (td + 2.0, lk((0.0, 0.5, 12.5), (0, 0, 0), 40, -260)),
                           (D, lk((0.0, 0.25, 12.0), (0, 0, 0), 40, -260))])
        m, s3 = G.scene(cam)
        m.draw(G.stars_mesh(), color=(1, 1, 1), glow=1.0, alpha=a)
        # t_che: sao cam đi ngang trước sao xanh đúng lúc câu "che ngôi kia"
        T0, P = PD3[5][1] + 0.9, 2.5
        g = 2 * math.pi * (u - T0) / P
        R1, R2, r1, r2 = 0.85, 1.35, 0.72, 0.60
        pA = np.array([-R1 * math.sin(g), 0, -R1 * math.cos(g)])
        pB = np.array([R2 * math.sin(g), 0, R2 * math.cos(g)])
        s = _sang_cap(u, T0, P)
        for p, r, c in ((pA, r1, G.C_XANH), (pB, r2, G.C_CAM)):
            G.ngoi_sao(m, s3, add, p, r, c, 0.9, quang=0.75 * s * a)
        for R in (R1, R2):
            s3.strip([(R * math.cos(q), 0, R * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 73)],
                     (0.6, 0.7, 0.9), px=2, a=0.35 * a)
        G.flush(img, m, s3)
        # đồ thị độ sáng vẽ theo thời gian
        x0, x1, yb, yt = 150, 930, 1090, 890
        line(img, (x0, yb), (x1, yb), (0.75, 0.8, 0.9), 4, 0.8 * a)
        line(img, (x0, yb), (x0, yt - 30), (0.75, 0.8, 0.9), 4, 0.8 * a)
        ts = np.linspace(td + 0.4, max(td + 0.41, u), 130)
        fx = lambda t: x0 + (x1 - x0 - 20) * (t - td - 0.4) / (D + 0.4 - td - 0.4)
        pts = [(fx(t), yb - 25 - (yb - yt - 40) * (_sang_cap(t, T0, P) - 0.45) / 0.55) for t in ts]
        polyline(img, pts, G.C_DO, 7, a)
        add_glow(add, *pts[-1], 70, (0.9 * a, 0.75 * a, 0.25 * a))
        G.chu(img, "Độ sáng", u, td + 0.4, y=835, size=36, x=235)
        G.chu(img, "Hai sao [che nhau]", u, td + 0.5, y=340, size=76)
        G.ghi_chu(img, "Hình mô phỏng", u, td + 0.4, y=1560)
    G.phu_de_khung(img, u, PD3)
