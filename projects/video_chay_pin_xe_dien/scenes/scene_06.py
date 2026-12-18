from .helpers_b import (
    G,
    N_PIN_HONG,
    PD6,
    SAC,
    cam_path,
    hien,
    lk,
    seg,
    smooth,
    t,
    ve_tang_tret,
)


def khung6(img, add, u, D):
    t1, t2, t4, t6, t7 = t(PD6, 1), t(PD6, 2), t(PD6, 4), t(PD6, 6), t(PD6, 7)
    a_anh = hien(u, t6 - 0.1, t7 + 0.15, 0.3)
    a3 = 1 - smooth(seg(u, t6 - 0.1, t6 + 0.2)) + smooth(seg(u, t7 - 0.15, t7 + 0.15))
    a3 = min(1.0, a3)
    if a3 > 0.01:
        cam = cam_path(u, [(0.0, lk((-3.6, 2.4, 4.6), (-1.5, 0.7, -1.3), 42)),
                           (t2, lk((-2.6, 1.6, 3.4), (-0.8, 0.4, -1.2), 42)),
                           (t4, lk((-3.8, 2.2, 3.8), (-1.7, 0.4, -1.2), 42)),
                           (t6, lk((-3.8, 2.2, 3.8), (-1.7, 0.4, -1.2), 42)),
                           (t7, lk((-5.0, 2.6, 5.8), (-2.0, 1.0, -1.0), 42)),
                           (D, lk((-5.4, 2.8, 6.4), (-2.1, 1.0, -1.0), 42))])
        m, s3 = G.scene(cam, 10, 60)
        dem = hien(u, t1 - 0.2, t2, 0.3)
        ve_tang_tret(m, s3, add, u, a=a3, toi=(0.55 * dem, 0.5, 0.5), led=1.0, sac_do=hien(u, t2, t4, 0.3),
                     ngap=hien(u, t4, t6, 0.4))
        G.flush(img, m, s3)
        # dấu X đỏ chỗ từng ý
        diem = [(t1, t2, (G.XE_O[0], 1.2, G.XE_O[2])), (t2 + 0.3, t4, SAC), (t4 + 0.3, t6, (G.XE_O[0], 0.4, G.XE_O[2])),
                (t7 + 0.3, None, (G.HX0, 1.1, -1.1))]
        for t0_, t1_, p in diem:
            x, y, z = cam.p(p)
            if z > 0 and u >= t0_:
                G.dau_x(img, x, y, 50, a=a3 * hien(u, t0_, t1_, 0.2))
    if a_anh > 0.01:
        G.anh(img, "pin_hong.jpg", u, t6 - 0.1, t7 + 0.15, cx=0.5, cy=0.5, z=(0.95, 1.05), f=0.3)
        G.toi_duoi(img, a_anh)
        G.nguon(img, N_PIN_HONG, a_anh)
    G.chu_tren(img, "[nguy cơ tăng lên]", u, 0.2, t1, y=380, size=80, width=1000)
    items = ["[1] sạc rồi [đi ngủ]", "[2] sạc [không đúng loại]", "[3] xe [từng ngập, va đập]",
             "[4] [độ pin] trôi nổi", "[5] xe [chắn lối thoát]"]
    for k, (a_, b_) in enumerate([(t1, t2), (t2, t4), (t4, t6), (t6, t7), (t7, None)]):
        G.chu_tren(img, items[k], u, a_, b_, y=380, size=76, width=1000)
    G.phu_de_khung(img, u, PD6)
