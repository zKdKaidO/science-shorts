from .helpers_b import (
    G,
    PD7,
    Ry,
    T,
    arrow3d,
    cam_path,
    cam_theo_xe,
    hien,
    math,
    seg,
    smooth,
    t,
    ve_xe_may,
)


def khung7(img, add, u, D):
    t1, t4, t5, t7, t8 = t(PD7, 1), t(PD7, 4), t(PD7, 5), t(PD7, 7), t(PD7, 8)
    s = 0.32 + 0.3 * seg(u, 0, D)
    cam = cam_path(u, [(0.0, cam_theo_xe(s, xa=2.4, cao=4.0, ben=0.3)),
                       (t7, cam_theo_xe(0.32 + 0.3 * t7 / D, xa=2.6, cao=4.6, ben=0.5)),
                       (D, cam_theo_xe(0.62, xa=1.2, cao=1.3, ben=1.0))])
    m, s3 = G.scene(cam, 20, 120)
    G.ve_deo(m, s3, add, u)
    X = G.dat_xe(s, k=0.38)
    G.ve_xe_tai(m, s3, add, X, u, spin=-u * 4)
    # xe máy: lúc đầu bám sát sau xe tải, rồi lùi xa
    lui = smooth(seg(u, t1 + 0.5, t1 + 2.0))
    s_m = s - 0.04 - 0.08 * lui
    Xm = G.dat_xe(s_m, k=0.3) @ T((0, 0, 1.0 * lui))
    ve_xe_may(m, Xm, 1.0)
    # vùng nguy hiểm trước và sau xe tải
    az = hien(u, t1, t4 + 0.3)
    if az > 0.01:
        for ds in (-0.05, 0.065):
            p = G.duong(s + ds) + (0, 0.1, 0)
            d = G.huong(s + ds)
            m.draw(G.box_mesh((2.0, 0.05, 1.7)), xform=T(tuple(p)) @ Ry(math.atan2(-d[2], d[0])),
                   color=(1.4, 0.15, 0.1), glow=0.6, alpha=0.4 * az)
    if u > t7:
        k = hien(u, t8, None, 0.4)
        p0 = G.apply(X, (2.4, 1.2, 0))
        p1 = G.apply(X, (2.4 - 3.2, 1.2, 0))
        m.draw(arrow3d(tuple(p0), tuple(p1), r_shaft=0.08, head_len=0.35, head_r=0.2), color=G.C_E, glow=0.8, alpha=k)
    G.flush(img, m, s3)
    if t5 - 0.1 < u < t7:
        x, y, z = cam.p(tuple(G.apply(X, (2.0, 2.4, 0))))
        if z > 0:
            G.song_coi(img, x, y, u, t5, a=hien(u, t5, t7, 0.3), r0=40, r1=260, color=(1.0, 0.8, 0.3))
    if az > 0.01:
        G.nhan(img, cam, tuple(G.duong(s - 0.05) + (0, 0.6, 0)), "[đừng ở đây]", u, t1 + 0.2, t4, dy=-40, size=42)
    G.chu_tren(img, "đừng bám [sát xe lớn]", u, t1, t4, y=380, size=80, width=1040)
    G.chu_tren(img, "[không vượt] ở khúc cua", u, t4, t5, y=380, size=66, width=1040)
    G.chu_tren(img, "nghe còi: [nhường đường]", u, t5, t7, y=380, size=68, width=1040)
    G.chu_tren(img, "số thấp:", u, t7, None, y=350, size=72, width=1040)
    G.chu_tren(img, "[động cơ gánh bớt]", u, t7 + 0.3, None, y=450, size=84, width=1040)
    G.phu_de_khung(img, u, PD7)
