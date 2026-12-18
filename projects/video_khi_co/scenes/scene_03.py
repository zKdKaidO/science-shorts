from .helpers_a import (
    G,
    PD3,
    Ry,
    cam_path,
    lk,
    math,
    seg,
    smooth,
    t,
    ve_mach,
)


def khung3(img, add, u, D):
    t1, t3, t7 = t(PD3, 1), t(PD3, 3), t(PD3, 7)
    av = 1 - smooth(seg(u, t1 - 0.2, t1 + 0.5))
    av2 = smooth(seg(u, t7 - 0.2, t7 + 0.5))
    ah = 1 - max(av, av2)
    if av > 0.01 or av2 > 0.01:
        camv = cam_path(u, [(0.0, lk((-6.0, 0.3, 0.6), (4, 0, 0), 55)), (t1 + 0.5, lk((-3.5, 0.2, 0.4), (4, 0, 0), 55)),
                            (t7 - 0.2, lk((-7, 0.6, 0.6), (4, 0, 0), 55)), (D, lk((-5, 0.4, 0.4), (4, 0, 0), 55))])
        m, s3 = G.scene(camv, 3, 30)
        ve_mach(m, s3, add, u, max(av, av2), bad=0.0 if u < t3 else smooth(seg(u, t7, t7 + 2)))
        G.flush(img, m, s3)
    if ah > 0.01:
        camh = cam_path(u, [(t1 - 0.3, lk((0.0, 0.8, 7.5), (0, 0, 0), 40)),
                            (t3, lk((2.2, 1.2, 4.8), (0, 0, 0), 40)),
                            (t7, lk((-2.5, 1.4, 4.6), (0, 0, 0), 40))])
        m, s3 = G.scene(camh, 3, 30)
        R = Ry(u * 0.25)
        co, o2, fl = [0] * 4, [0] * 4, [0] * 4
        tco = [t3 + 0.2, t(PD3, 4), t(PD3, 5), t(PD3, 6)]
        for i in range(4):
            cyc = 0.5 + 0.5 * math.sin(u * 2.2 + i * 1.6)
            o2[i] = cyc if u < tco[i] else max(0.0, cyc * (1 - seg(u, tco[i], tco[i] + 0.4)))
            co[i] = smooth(seg(u, tco[i] - 0.6, tco[i]))
            fl[i] = 1 - seg(u, tco[i], tco[i] + 0.5) if u >= tco[i] else 0.0
        # quay hemoglobin: vẽ trong hệ quay R bằng cách xoay vị trí chỗ gắn
        sites0 = G.HB_SITES
        G.HB_SITES = [G.apply(R, d) for d in sites0]
        G.ve_hemoglobin(m, s3, add, u, a=ah, co=co, o2=o2, flash=fl)
        G.HB_SITES = sites0
        G.flush(img, m, s3)
        if u < t3:
            for k in range(4):
                d = G.apply(R, sites0[k])
                G.nhan(img, camh, tuple(d * 1.5), "[%d]" % (k + 1), u, t(PD3, 2) + 0.25 * k, t3, dy=-40, size=48,
                       a=ah)
    G.chu_tren(img, "hemoglobin: [4 chỗ] chở ô-xi", u, t1, t3, y=380, size=68, width=1000)
    G.chu_tren(img, "CO bám chặt [gấp 200 lần]", u, t(PD3, 4), t7, y=380, size=70, width=1000)
    G.chu_tren(img, "não và tim [thiếu ô-xi]", u, t(PD3, 8), None, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD3)
