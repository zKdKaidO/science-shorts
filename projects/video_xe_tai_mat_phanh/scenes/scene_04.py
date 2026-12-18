from .helpers_a import (
    G,
    PD4,
    S,
    T,
    arrow3d,
    cam_theo_xe,
    hien,
    lk,
    math,
    seg,
    smooth,
    t,
)


def khung4(img, add, u, D):
    t1, t2, t4, t7, t8 = t(PD4, 1), t(PD4, 2), t(PD4, 4), t(PD4, 7), t(PD4, 8)
    ad = 1 - smooth(seg(u, t4 - 0.3, t4 + 0.3)) + smooth(seg(u, t8 - 0.3, t8 + 0.3))
    ad = min(1.0, ad)
    if ad > 0.01:
        s = 0.05 + 0.12 * seg(u, 0, t4) if u < t8 - 0.3 else 0.45 + 0.25 * smooth(seg(u, t8, D))
        cam = cam_theo_xe(s, xa=1.0, cao=1.0, ben=1.0)
        m, s3 = G.scene(cam, 20, 120)
        G.ve_deo(m, s3, add, u, a=ad)
        X = G.dat_xe(s, k=0.38)
        G.ve_xe_tai(m, s3, add, X, u, a=ad, hot=0.0 if u < t8 else 0.4 * seg(u, t8, D), spin=-u * 4)
        if t2 - 0.2 < u < t4:
            k = hien(u, t2, t4, 0.3)
            p0 = G.apply(X, (2.4, 1.2, 0))
            p1 = G.apply(X, (2.4 - 3.2 * (0.6 + 0.4 * k), 1.2, 0))
            m.draw(arrow3d(tuple(p0), tuple(p1), r_shaft=0.08, head_len=0.35, head_r=0.2), color=G.C_E, glow=0.8, alpha=ad * k)
        G.flush(img, m, s3)
        if t2 - 0.2 < u < t4:
            G.nhan(img, cam, tuple(G.apply(X, (1.0, 2.8, 0))), "[động cơ] ghìm xe", u, t2 + 0.2, t4, dy=-80, size=46)
    a_sp = 1 - ad
    if a_sp > 0.01:
        cam = lk((0, 0, 6.6), (0, 0, 0), 40)
        m, s3 = G.scene(cam, 10, 40)
        tt = max(0.0, u - t4)
        h_trai = 0.25 + 0.75 * smooth(seg(u, t4, t8))
        nhip = 0.5 + 0.5 * math.sin(tt * 3.2)
        h_phai = 0.25 + 0.25 * nhip
        G.ve_tang_trong(m, s3, add, T((-0.82, -0.1, 0)) @ S(0.5), u, a=a_sp, heat=h_trai, spin=-u * 3)
        G.ve_tang_trong(m, s3, add, T((0.82, -0.1, 0)) @ S(0.5), u, a=a_sp, heat=h_phai, ep=0.3 + 0.7 * nhip,
                        spin=-u * 3)
        G.flush(img, m, s3)
        G.chu_xy(img, "rà phanh suốt dốc", 280, 650, u, t4, t8, size=44, a=a_sp, width=440)
        G.chu_xy(img, "phanh [dứt khoát] rồi nhả", 800, 650, u, t4, t8, size=44, a=a_sp, width=440)
        if u > t7:
            G.dau_x(img, 280, 960, 60, a=a_sp * hien(u, t7, t8, 0.25))
    G.chu_tren(img, "về [số thấp] từ đỉnh đèo", u, 0.2, t4, y=380, size=74, width=1040)
    G.chu_tren(img, "phanh [dứt khoát] rồi nhả", u, t4, t7, y=380, size=64, width=1040)
    G.chu_tren(img, "[không rà phanh] suốt dốc", u, t7, t8, y=380, size=64, width=1040)
    G.chu_tren(img, "[về số sớm], đừng chờ", u, t8, None, y=380, size=78, width=1040)
    G.phu_de_khung(img, u, PD4)
