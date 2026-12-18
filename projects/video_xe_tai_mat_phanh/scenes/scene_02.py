from .helpers_a import (
    G,
    PD2,
    T,
    cam_path,
    hien,
    lk,
    np,
    seg,
    smooth,
    t,
)


def khung2(img, add, u, D):
    t1, t3, t4, t6, t7 = t(PD2, 1), t(PD2, 3), t(PD2, 4), t(PD2, 6), t(PD2, 7)
    s = 0.03 + 0.55 * smooth(seg(u, 0.5, t7 + 0.5))
    hot = smooth(seg(u, t4, D))
    ad = 1 - smooth(seg(u, t7 - 0.2, t7 + 0.4))
    if ad > 0.01:
        cam = cam_path(u, [(0.0, lk((-22, 13, 18), (-6, 4, 0), 40)), (t3, lk((-19, 12, 17), (-3, 3.5, 0), 40)),
                           (t4 + 0.5, lk((-12, 10, 15), (-2, 3.5, 0), 40)), (t7, lk((-4, 7, 12), (2, 2.5, 0.5), 40))])
        m, s3 = G.scene(cam, 20, 120)
        G.ve_deo(m, s3, add, u, a=ad)
        X = G.dat_xe(s, k=0.6)
        G.ve_xe_tai(m, s3, add, X, u, a=ad, hot=hot * 0.8, spin=-u * 6)
        # năng lượng xanh chảy vào các bánh
        if u > t4:
            for i in range(24):
                ph = (u * 0.9 + G.hsh(i, 5)) % 1.0
                w = G.TRUCK_WHEELS[i % 6]
                p0 = G.apply(X, (0.2, 1.8, 0)) + np.array([0, 1.2, 0])
                p1 = G.apply(X, w)
                q = p0 * (1 - ph) + p1 * ph
                s3.sphere(tuple(q), 0.07, G.mix(G.C_E, G.C_HOT, ph), a=ad * hien(u, t4, None) * (1 - ph * 0.3))
        # thước độ cao
        a_th = ad * hien(u, t1, t4)
        if a_th > 0.01:
            s3.line((-G.DEO_L / 2 - 1.5, 6.5, -4.0), (-G.DEO_L / 2 - 1.5, 0.0, -4.0), (1.0, 0.85, 0.2), width=0.12, a=a_th)
            s3.line((-G.DEO_L / 2 - 1.5, 0.0, -4.0), (G.DEO_L / 2, 0.0, -4.0), (1.0, 0.85, 0.2), width=0.06, a=a_th * 0.6)
        G.flush(img, m, s3)
        if a_th > 0.01:
            G.nhan(img, cam, (-G.DEO_L / 2 - 1.5, 3.2, -4.0), "[300 m]", u, t1, t3, dx=-10, dy=0, size=56)
        G.nhan(img, cam, tuple(G.apply(X, (0, 2.6, 0))), "[30 tấn]", u, 0.3, t1 + 0.6, dy=-70, size=52)
        if t3 - 0.1 <= u < t4 + 0.4:
            v = 260 * smooth(seg(u, t3, t4 - 0.2))
            G.dem_so(img, u, t3, round(v / 10) * 10, 3, "≈", "lít nước sôi", 1110, size=72, t1=t4 + 0.4)
    at = 1 - ad
    if at > 0.01:
        cam = cam_path(u, [(t7 - 0.3, lk((0.9, 0.4, 7.2), (0, 0, 0), 40)), (D, lk((-0.7, 0.3, 6.4), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        h = 0.45 + 0.55 * smooth(seg(u, t7, D - 0.5))
        G.ve_tang_trong(m, s3, add, T((0, 0, 0)), u, a=at, heat=h, spin=-u * 3)
        G.flush(img, m, s3)
        G.nhan(img, cam, (0.0, -1.05, 0.3), "tang trống", u, t(PD2, 8), None, dy=70, size=42)
    G.chu_tren(img, "30 tấn, đèo [300 m]", u, 0.2, t3, y=380, size=84, width=1040)
    G.chu_tren(img, "đủ đun sôi [khoảng 260 lít]", u, t3, t4 + 0.4, y=380, size=62, width=1040)
    G.chu_tren(img, "năng lượng [thành nhiệt]", u, t4 + 0.4, t7, y=380, size=64, width=1040)
    G.chu_tren(img, "tang trống [hàng trăm °C]", u, t7, None, y=380, size=66, width=1040)
    G.phu_de_khung(img, u, PD2)
