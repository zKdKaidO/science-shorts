from .helpers_b import (
    G,
    GRAINS,
    PD8,
    Rx,
    S,
    T,
    cam_path,
    circle,
    helix_tube,
    lk,
    math,
    np,
    seg,
    smooth,
    sphere_mesh,
    t,
)


def khung8(img, add, u, D):
    t1, t3, t7, t8, t9, t10, t11 = (t(PD8, i) for i in (1, 3, 7, 8, 9, 10, 11))
    if u < t3 or u > t11:
        # máy báo gas phóng to, xuyên vào trong
        tt = u if u < t3 else u - t11
        cam = cam_path(tt, [(0.0, lk((0.9, 0.5, 2.4), (0, 0, 0), 36)), (3.0, lk((0.35, 0.25, 0.9), (0, 0, 0), 36)),
                            (6.0, lk((0.2, 0.18, 0.55), (0, 0, 0), 34))]) if u < t3 else \
            lk((0.9, 0.5, 2.6), (0, 0, 0), 36)
        m, s3 = G.scene(cam, 6, 30)
        alarm = 1.0 if u > t11 else 0.0
        X = S(6.0)
        body, grill = G.detector_mesh()
        xr = smooth(seg(u, 1.2, 2.6)) if u < t3 else 0.0
        m.draw(body, xform=X, color=(0.92, 0.93, 0.95), metal=0.1, alpha=1 - 0.8 * xr)
        m.draw(grill, xform=X @ T((0, 0, 0.03)) @ Rx(math.pi / 2), color=(0.55, 0.57, 0.6), metal=0.6,
               alpha=1 - 0.7 * xr)
        led = alarm * (0.5 + 0.5 * math.sin(u * 14))
        m.draw(sphere_mesh(0.07, 14), xform=T((0.33, 0.18, 0.17)), color=G.mix((0.2, 0.9, 0.3), G.C_RED, alarm),
               glow=0.6 + 1.4 * led)
        if xr > 0:
            heat = smooth(seg(u, t(PD8, 2), t(PD8, 2) + 1.0))
            m.draw(sphere_mesh(0.07, 20), xform=T((0, 0, 0.05)), color=(0.85, 0.82, 0.78), alpha=xr)
            m.draw(helix_tube(0.075, 0.006, 5, 0.12, 8), xform=T((0, -0.06, 0.05)),
                   color=G.mix((0.5, 0.5, 0.5), (1.6, 0.5, 0.1), heat), glow=heat, alpha=xr)
        G.flush(img, m, s3)
        if xr > 0.5 and u < t3:
            G.nhan(img, cam, (0, 0.06, 0.05), "[thiếc điôxit]", u, t1, t3, dy=-200)
        if alarm:
            for k in range(3):
                ph = (u * 1.2 + k / 3) % 1.0
                circle(img, (540, 900), 120 + 420 * ph, (1.0, 0.25, 0.2), width=10, a=0.7 * (1 - ph))
    else:
        cam = cam_path(u, [(t3, lk((0.6, 1.4, 4.6), (0, 0.2, 0), 38)), (t11, lk((-0.4, 1.0, 4.0), (0, 0.2, 0), 38))])
        m, s3 = G.scene(cam, 8, 40)
        for g in GRAINS:
            m.draw(sphere_mesh(0.42, 28), xform=T(g), color=(0.78, 0.76, 0.72), metal=0.2)
        free = smooth(seg(u, t9, t9 + 1.0))
        for i, g in enumerate(GRAINS):
            for j in range(4):
                ang = 0.5 + j * 0.75
                n = np.array((math.cos(ang), math.sin(ang), 0.35))
                n /= np.linalg.norm(n)
                po = np.array(g) + n * 0.46
                # ô-xi rời đi cùng gas khi gas tới
                tk = t8 + 0.15 * (i * 4 + j) / 4
                leave = smooth(seg(u, tk, tk + 0.8))
                pO = po + n * 1.6 * leave
                s3.sphere(tuple(pO), 0.09, G.C_O2, a=1 - leave)
                if u > t7 - 0.2:                         # phân tử gas bay tới
                    pg = po + n * (1.8 * (1 - smooth(seg(u, t7 - 0.2, tk))) + 1.6 * leave) + (0.05, 0.05, 0)
                    s3.sphere(tuple(pg), 0.11, G.C_GAS, a=smooth(seg(u, t7 - 0.2, t7 + 0.3)) * (1 - leave))
                # electron: bị giữ cạnh ô-xi, rồi chảy dọc chuỗi hạt
                if free < 1:
                    pe = po - n * 0.08
                    s3.glow(add, tuple(pe), 0.07 * (1 - free), G.C_E)
        if free > 0:
            for k in range(14):
                ph = (u * 0.45 + k / 14) % 1.0
                x = -2.0 + 4.0 * ph
                s3.glow(add, (x, 0.1 * math.sin(x * 2.2), 0.43), 0.08 * free, G.C_E)
        G.flush(img, m, s3)
        s3.flush(img)
        G.nhan(img, cam, (GRAINS[1][0], GRAINS[1][1] - 0.45, 0.4), "hạt [thiếc điôxit]", u, t3, t8, dy=100)
        G.nhan(img, cam, np.array(GRAINS[2]) + (0.3, 0.6, 0.3), "[ô-xi]", u, t(PD8, 4), t7, dy=-60)
        G.nhan(img, cam, np.array(GRAINS[3]) + (0.0, 0.9, 0.3), "[gas]", u, t7, t9, dy=-60)
        r = 0.88 - 0.72 * smooth(seg(u, t10 - 0.3, t10 + 0.8))
        G.gauge(img, 870, 980, 105, r, "điện trở")
    G.chu_tren(img, "cảm biến [thiếc điôxit]", u, t1, t3, y=340, size=70)
    G.chu_tren(img, "nung [vài trăm °C]", u, t(PD8, 2), t3, y=440, size=70)
    G.chu_tren(img, "không khí sạch: [điện trở cao]", u, t(PD8, 6), t7, y=380, size=62)
    G.chu_tren(img, "có gas: [điện trở tụt]", u, t10, t11, y=380, size=70)
    G.chu_tren(img, "báo khi gas [còn rất loãng]", u, t11, None, y=400, size=74)
    G.phu_de_khung(img, u, PD8)
