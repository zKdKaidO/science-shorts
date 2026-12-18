from .helpers_b import (
    G,
    N_RCD,
    N_RCDMO,
    PD6,
    cam_path,
    impact_shake,
    lk,
    seg,
    smooth,
    t,
)


def khung6(img, add, u, D):
    t1, t2, t3, t5, t7, t8 = (t(PD6, i) for i in (1, 2, 3, 5, 7, 8))
    a0 = G.anh(img, "rcd.jpg", u, -0.4, t1 + 0.3, cx=0.5, cy=0.5, z=(0.96, 1.08))
    a1 = G.anh(img, "rcd_mo.jpg", u, t1, t2 + 0.3, cx=0.3, cy=0.5, z=(1.0, 1.1))
    if max(a0, a1) > 0.01:
        G.toi_duoi(img, max(a0, a1))
    G.nguon(img, N_RCD, a0)
    G.nguon(img, N_RCDMO, a1)
    if u > t2 - 0.2:
        a = smooth(seg(u, t2 - 0.2, t2 + 0.3))
        cam = cam_path(u, [(t2, lk((2.2, 2.6, 4.6), (0.3, 0.2, 0), 40)), (t5, lk((-1.8, 1.8, 4.6), (0.3, 0.2, 0), 40)),
                           (D, lk((1.8, 2.2, 4.8), (0.6, 0.4, 0), 40))])
        m, s3 = G.scene(cam, 10, 40)
        ro = smooth(seg(u, t5, t5 + 0.5))
        lech = smooth(seg(u, t7, t7 + 0.4))
        ngat = smooth(seg(u, t8, t8 + 0.25))
        G.ve_aptomat_trong(m, s3, add, u, a=a, can_bang=1 - ro, ro=ro, lech=lech, ngat=ngat)
        G.flush(img, m, s3)
        G.nhan(img, cam, (-0.22, 1.6, 0), "[dây đi]", u, t2, t5, dx=-90, dy=0, size=42, a=a)
        G.nhan(img, cam, (0.22, 1.6, 0), "[dây về]", u, t2 + 0.2, t5, dx=90, dy=0, size=42, a=a)
        G.nhan(img, cam, (0.8, 0.0, 0.8), "[vòng từ]", u, t2 + 0.4, t3, dy=80, size=42, a=a)
        G.nhan(img, cam, (1.6, 1.8, -0.6), "[OFF]", u, t8 + 0.2, None, dy=-60, size=56, a=a)
    G.chu_tren(img, "[aptomat chống giật]", u, 0.2, t2, y=380, size=72, width=1040)
    G.chu_tren(img, "dòng đi = [dòng về]", u, t3, t5, y=380, size=84, width=1040)
    G.chu_tren(img, "rò điện: [lệch dòng]", u, t5, t8, y=380, size=84, width=1040)
    G.chu_tren(img, "[ngắt] dưới 0,3 giây", u, t8, None, y=380, size=84, width=1040)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t8 + 0.2, 5.0)
