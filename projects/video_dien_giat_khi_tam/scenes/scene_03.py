from .helpers_a import (
    CAM_NGUOI,
    G,
    PD3,
    cam_nha_tam,
    cam_path,
    hien,
    impact_shake,
    lk,
    math,
    seg,
    smooth,
    t,
)


def khung3(img, add, u, D):
    t1, t2, t3, t5, t7 = (t(PD3, i) for i in (1, 2, 3, 5, 7))
    aw = 1 - smooth(seg(u, t3 - 0.2, t3 + 0.3))
    if aw > 0.01:
        cam = cam_path(u, [(0.0, lk((0, 0, 6.5), (0, 0, 0), 40)), (t3, lk((0.8, 0.5, 5.4), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        for i in range(26):
            p = ((G.hsh(i, 1) - 0.5) * 3.2 + 0.15 * math.sin(u * 0.7 + i), (G.hsh(i, 2) - 0.5) * 5.0 + 0.15 * math.cos(u * 0.6 + i),
                 (G.hsh(i, 3) - 0.5) * 2.0)
            G.phan_tu_nuoc(s3, p, u * 0.8 + i, a=aw)
        ai = smooth(seg(u, t1, t1 + 0.8))
        for i in range(12):
            ten, c, r = G.ION_LOAI[i % 3]
            p = ((G.hsh(i, 4) - 0.5) * 3.0 + 0.25 * math.sin(u * 0.9 + i), (G.hsh(i, 5) - 0.5) * 4.6, 0.6 + 0.4 * G.hsh(i, 6))
            s3.sphere(p, r * ai + 0.001, c, a=aw * ai)
            s3.glow(add, p, 0.3 * ai * aw, (1.0, 1.0, 1.0))
        G.flush(img, m, s3)
        for i in range(3):
            ten, c, r = G.ION_LOAI[i]
            p = ((G.hsh(i, 4) - 0.5) * 3.0 + 0.25 * math.sin(u * 0.9 + i), (G.hsh(i, 5) - 0.5) * 4.6, 0.6 + 0.4 * G.hsh(i, 6))
            G.nhan(img, cam, p, "[%s]" % ten, u, t1 + 0.6 + 0.2 * i, t3, dy=-50, size=42, a=aw)
    an = 1 - aw
    if an > 0.01:
        cam = cam_nha_tam(u, [(t3 - 0.2, CAM_NGUOI[0], CAM_NGUOI[1]), (t5, (-1.6, 1.4, 2.6), (0.3, 0.9, -0.6)),
                              (D, (-2.2, 1.8, 3.2), (0.3, 0.9, -0.7))])
        m, s3 = G.scene(cam, 10, 40)
        G.ve_nha_tam(m, s3, add, u, a=an, run=smooth(seg(u, t7, t7 + 0.5)))
        G.cham_chay(s3, add, G.DUONG_NGUOI, u, n=int(26 * smooth(seg(u, t7 - 0.5, t7 + 0.5))), toc=0.45, a=an)
        G.flush(img, m, s3)
        if u < t5 + 0.6:
            v = 0.85 - 0.7 * smooth(seg(u, t(PD3, 4), t(PD3, 4) + 1.2))
            G.gauge(img, 860, 760, 100, v, "điện trở da", red_from=1.1, a=an * hien(u, t3, t5 + 0.6))
        G.nhan(img, cam, (0.25, 0.02, -0.2), "[sàn ướt]", u, t5, t7, dy=60, size=44, a=an)
    G.chu_tren(img, "nước máy có [ion]", u, t1, t3, y=380, size=84, width=1040)
    G.chu_tren(img, "da ướt: [điện trở giảm]", u, t3, t5 + 0.6, y=380, size=72, width=1040)
    G.chu_tren(img, "dòng điện [đi qua tim]", u, t7, None, y=380, size=76, width=1040)
    G.phu_de_khung(img, u, PD3)
    return impact_shake(u, t7, 3.0)
