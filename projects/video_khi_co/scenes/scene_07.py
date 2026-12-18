from .helpers_b import (
    G,
    PD7,
    Ry,
    T,
    cam_path,
    lk,
    math,
    seg,
    smooth,
    t,
)


def khung7(img, add, u, D):
    t2, t4, t5, t7, t9 = t(PD7, 2), t(PD7, 4), t(PD7, 5), t(PD7, 7), t(PD7, 9)
    cam = cam_path(u, [(0.0, lk((0.9, 1.9, 2.4), (-1.6, 1.5, -0.3), 42)),
                       (t4 - 0.3, lk((1.2, 1.9, 2.6), (-1.4, 1.3, -0.4), 42)),
                       (t4 + 0.8, lk((2.9, 2.5, 3.8), (-0.3, 0.6, -0.8), 42)),
                       (t9, lk((2.6, 2.2, 3.4), (-0.4, 0.6, -0.8), 42)),
                       (D, lk((3.1, 2.6, 4.2), (-0.5, 0.8, -0.6), 42))])
    m, s3 = G.scene(cam, 10, 60)
    gone = smooth(seg(u, t5 + 0.6, t5 + 1.4))
    G.ve_phong(m, s3, add, u, door=0.9 * smooth(seg(u, t9, t9 + 1.0)), win_open=smooth(seg(u, t9 + 0.3, t9 + 1.3)),
               brazier=1 - gone, ember=1 - gone, heater=smooth(seg(u, t5 + 1.0, t5 + 1.8)), warm=0.6,
               person=1.0)
    Xd = T(G.DET_WALL) @ Ry(math.pi / 2)
    G.ve_may_bao(m, s3, add, Xd, u, alarm=0.0)
    G.flush(img, m, s3)
    G.nhan(img, cam, G.DET_WALL, "máy báo CO", u, 0.3, t4, dy=-110)
    if t5 < u < t5 + 1.5:
        x, y, _ = cam.p((G.BRAZIER[0], 0.15, G.BRAZIER[2]))
        G.dau_x(img, x, y, 70, a=smooth(seg(u, t5, t5 + 0.3)) * (1 - seg(u, t5 + 1.0, t5 + 1.5)))
    G.chu_tren(img, "giá ≈ [1.500.000 đ]", u, t2, t4, y=360, size=76)
    G.chu_tren(img, "giá rao bán lẻ tham khảo, 12/2026", u, t2 + 0.2, t4, y=450, size=34, width=1000)
    G.chu_tren(img, "[không đốt than] trong phòng kín", u, t4, t7, y=380, size=70, width=1000)
    for i, txt in enumerate(["[mở hết cửa]", "ra [chỗ thoáng]", "gọi [115]"]):
        G.chu_tren(img, txt, u, (t9, t(PD7, 10), t(PD7, 11))[i], None, y=330 + 100 * i, size=74)
    G.phu_de_khung(img, u, PD7)
