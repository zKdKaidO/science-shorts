from .helpers_b import (
    G,
    PD5,
    RECT,
    T,
    arrow3d,
    cam_path,
    cam_theo_xe,
    hien,
    lk,
    seg,
    smooth,
    t,
)


def khung5(img, add, u, D):
    t1, t2, t4, t6, t7 = t(PD5, 1), t(PD5, 2), t(PD5, 4), t(PD5, 6), t(PD5, 7)
    ad = 1 - smooth(seg(u, t7 - 0.3, t7 + 0.3))
    if ad > 0.01:
        s = 0.2 + 0.25 * seg(u, 0, t7)
        cam = cam_theo_xe(s, xa=1.1, cao=1.1, ben=-1.0)
        m, s3 = G.scene(cam, 20, 120)
        G.ve_deo(m, s3, add, u, a=ad)
        X = G.dat_xe(s, k=0.38)
        qt = hien(u, t2 - 0.2, t4 + 0.2, 0.4)
        G.ve_xe_tai(m, s3, add, X, u, a=ad, qua_tai=qt, hot=0.3 * qt, spin=-u * 5)
        k_ghim = (1 - smooth(seg(u, t(PD5, 5), t6))) * hien(u, t4, t7, 0.3)
        if k_ghim > 0.01:
            p0 = G.apply(X, (2.4, 1.2, 0))
            p1 = G.apply(X, (2.4 - 3.0, 1.2, 0))
            m.draw(arrow3d(tuple(p0), tuple(p1), r_shaft=0.08, head_len=0.35, head_r=0.2), color=G.C_E, glow=0.8,
                   alpha=ad * k_ghim)
        G.flush(img, m, s3)
        if t2 - 0.2 < u < t4 + 0.2:
            v = 0.55 + 0.35 * smooth(seg(u, t(PD5, 3), t(PD5, 3) + 1.0))
            G.thanh_nang_luong(img, 110, 1110, 700, v, a=ad * qt)
            G.chu_xy(img, "năng lượng", 150, 1180, u, t2, t4 + 0.2, size=38, width=400)
        if t4 < u < t7:
            G.chu_xy(img, "[N]", 920, 760, u, t4 + 0.2, t7, size=150, width=300)
            G.dau_x(img, 920, 760, 80, a=ad * hien(u, t6, t7, 0.25))
    at = 1 - ad
    if at > 0.01:
        cam = cam_path(u, [(t7 - 0.3, lk((0.8, 0.5, 7.2), (0, 0, 0), 40)), (D, lk((-0.6, 0.3, 6.4), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_tang_trong(m, s3, add, T((0, 0, 0)), u, a=at, heat=0.3, mon=smooth(seg(u, t(PD5, 8), t(PD5, 8) + 0.8)),
                        spin=-u * 2)
        G.flush(img, m, s3)
        if u > t(PD5, 9) - 0.1:
            a = at * hien(u, t(PD5, 9) - 0.1, None)
            for i in range(16):
                ph = (u * 1.8 + G.hsh(i, 12)) % 1.0
                img.put(RECT, 760 + 260 * ph, 1060 - 120 * ph * (G.hsh(i, 13) - 0.3), 12 - 7 * ph, 12 - 7 * ph,
                        (0.92, 0.96, 1.0), 0.7 * (1 - ph) * a)
            G.chu_xy(img, "xì hơi", 870, 1150, u, t(PD5, 9), None, size=40, width=300)
    G.chu_tren(img, "phanh [nóng nhanh hơn]", u, 0.2, t2, y=380, size=70, width=1040)
    G.chu_tren(img, "[1] [chở quá tải]", u, t2, t4, y=380, size=84, width=1040)
    G.chu_tren(img, "[2] [thả trôi] số 0", u, t4, t7, y=380, size=84, width=1040)
    G.chu_tren(img, "[3] má phanh mòn, [rò hơi]", u, t7, None, y=380, size=62, width=1040)
    G.phu_de_khung(img, u, PD5)
