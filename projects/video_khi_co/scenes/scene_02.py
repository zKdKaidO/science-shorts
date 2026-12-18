from .helpers_a import (
    G,
    PD2,
    cam_path,
    lk,
    phan_ung,
    seg,
    smooth,
    t,
    win_g,
)


def khung2(img, add, u, D):
    t3, t4, t6, t7, t9 = t(PD2, 3), t(PD2, 4), t(PD2, 6), t(PD2, 7), t(PD2, 9)
    # cận cảnh phân tử (0 → t3) rồi lần nữa lúc ô-xi cạn (t4 → t7)
    am = 1 - smooth(seg(u, t3 - 0.2, t3 + 0.4))
    am2 = smooth(seg(u, t4, t4 + 0.5)) * (1 - smooth(seg(u, t7 - 0.3, t7 + 0.3)))
    if am > 0.01 or am2 > 0.01:
        camm = cam_path(u, [(0.0, lk((0.0, 2.4, 3.4), (0, 0.6, 0), 40)), (D, lk((1.2, 2.0, 2.9), (0, 0.7, 0), 38))])
        m, s3 = G.scene(camm, 5, 40)
        o2 = 1.0 if u < t4 else 1.0 - 0.65 * seg(u, t4, t4 + 2.0)
        phan_ung(m, s3, add, u, max(am, am2), o2, ra_co=u > t4 + 0.5)
        G.flush(img, m, s3)
        if am > 0.5:
            G.nhan(img, camm, (0.0, 0.24, 0.0), "[C] than", u, 0.6, t(PD2, 1), dy=110)
            G.nhan(img, camm, (-1.0, 1.6, 0.5), "[O2] ô-xi", u, 0.9, t(PD2, 1), dy=-60)
    ar = 1 - max(am, am2)
    if ar > 0.01:
        cam = cam_path(u, [(t3 - 0.5, lk((3.2, 2.6, 4.6), (-0.3, 0.8, -0.6), 40)),
                           (t9, lk((2.7, 2.1, 3.6), (-0.2, 0.7, -0.8), 40)),
                           (D, lk((1.6, 1.5, 1.6), (0.2, 0.6, -1.0), 40))])
        m, s3 = G.scene(cam, 10, 60)
        G.ve_phong(m, s3, add, u, a=ar, breath=1.0)
        lv = 0.15 * seg(u, t3, t6) + 0.85 * smooth(seg(u, t6, D))
        G.dam_co(s3, u, lv, a=ar)
        G.flush(img, m, s3)
        o2v = 0.92 - 0.45 * smooth(seg(u, t3, D))
        G.gauge(img, 900, 760, 95, o2v, "ô-xi", red_from=1.1, a=ar * win_g(u, t3, None))
    G.chu_tren(img, "đủ ô-xi: [CO2]", u, t(PD2, 1), t3, y=380)
    G.chu_tren(img, "thiếu ô-xi: [CO]", u, t(PD2, 5), t7, y=380)
    G.chu_tren(img, "[không màu, không mùi]", u, t7, None, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD2)
