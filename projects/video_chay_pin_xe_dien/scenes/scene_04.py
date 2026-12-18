from .helpers_a import (
    G,
    GOC,
    N_NHIET,
    PD4,
    Ry,
    T,
    cam_path,
    hien,
    impact_shake,
    lk,
    math,
    seg,
    smooth,
    t,
)


def khung4(img, add, u, D):
    t1, t2, t4, t6, t8 = t(PD4, 1), t(PD4, 2), t(PD4, 4), t(PD4, 6), t(PD4, 8)
    if u < t6 + 0.4:
        a = 1 - smooth(seg(u, t6 - 0.1, t6 + 0.4))
        cam = cam_path(u, [(0.0, lk((2.6, 1.6, 8.8), (0, 0.2, 0), 36)), (t6, lk((-2.4, 1.0, 8.0), (0, 0.2, 0), 36))])
        m, s3 = G.scene(cam, 10, 60)
        h = 0.3 + 0.7 * smooth(seg(u, 0.2, t6))
        G.ve_cell(m, s3, add, T((0, 0, 0)) @ Ry(u * 0.3), a=a, heat=h, swell=smooth(seg(u, t4, t6)))
        G.flush(img, m, s3)
        if u < t2:
            v = 60 + 140 * smooth(seg(u, 0.3, t1 + 0.6))
            G.dem_so(img, u, 0.2, round(v / 5) * 5, 3, "nhiệt độ", "°C", 1120, size=84, t1=t2)
        if u >= t2:
            toc = 0.25 + 1.2 * smooth(seg(u, t2, t6))
            ph = 0.25 * (u - t2) + 0.6 * smooth(seg(u, t2, t6)) * (u - t2)
            G.vong_lap(img, 540, 900, 330, ph, 1.0, a=a * hien(u, t2, None))
    a_th = hien(u, t6 - 0.1, t8 + 0.2, 0.3)
    if a_th > 0.01:
        G.clip(img, "nhiet", u, t6 - 0.1, t8 + 0.2, toc=1.5, zoom=(1.0, 1.05))
        G.toi_duoi(img, a_th)
        G.nguon(img, N_NHIET, a_th)
    if u > t8 - 0.2:
        a = smooth(seg(u, t8 - 0.2, t8 + 0.3))
        cam = cam_path(u, [(t8 - 0.2, lk((6.0, 7.5, 10.5), (0, 0, 0), 38)), (D, lk((8.0, 9.0, 12.5), (0, 0, 0), 38))])
        m, s3 = G.scene(cam, 10, 80)

        def heat(i, j):
            d = math.hypot(i - GOC[0], j - GOC[1])
            t0 = t8 + 1.1 * d
            return smooth(seg(u, t0 - 0.9, t0 + 0.3))

        G.ve_khoi_pin(m, s3, add, a=a, heat=heat)
        for i in range(G.PACK_NX):
            for j in range(G.PACK_NZ):
                h = heat(i, j)
                if h > 0.85 and (i + j) % 2 == 0:
                    x, _, z = G.pack_pos(i, j)
                    G.tia_phun(s3, add, (x, G.CELL_H / 2 + 0.3, z), (0.0, 1.0, 0.0), u + i * 0.37, a=a * (h - 0.85) / 0.15,
                               size=0.7, n=22)
        G.flush(img, m, s3)
        for k, (i, j) in enumerate([GOC, (1, 1), (2, 1)]):
            G.nhan(img, cam, G.pack_pos(i, j)[:1] + (G.CELL_H / 2 + 0.6,) + G.pack_pos(i, j)[2:], "[%d]" % (k + 1),
                   u, t8 + 1.1 * math.hypot(i - GOC[0], j - GOC[1]) - 0.2, None, dy=-70, size=56)
    G.chu_tren(img, "trên [150–200°C]", u, 0.2, t2, y=380, size=84, width=1000)
    G.chu_tren(img, "[càng nóng] càng nóng hơn", u, t2, t6, y=380, size=76, width=1000)
    G.chu_tren(img, "[lửa và khói độc]", u, t(PD4, 7), t8, y=380, size=80, width=1000)
    G.chu_tren(img, "lan [từng viên một]", u, t8, None, y=380, size=80, width=1000)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t(PD4, 7), 5.0)
