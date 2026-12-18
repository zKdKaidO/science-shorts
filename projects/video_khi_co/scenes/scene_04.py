from .helpers_a import (
    G,
    PD4,
    cam_path,
    lk,
    seg,
    smooth,
    t,
)


def khung4(img, add, u, D):
    t3, t5, t8 = t(PD4, 3), t(PD4, 5), t(PD4, 8)
    cam = cam_path(u, [(0.0, lk((2.4, 2.5, 2.6), (0.3, 0.5, -0.9), 40)),
                       (t3, lk((1.9, 1.6, 1.2), (0.5, 0.5, -1.2), 38)),
                       (t8 - 0.3, lk((1.7, 1.4, 1.0), (0.4, 0.5, -1.2), 38)),
                       (t8 + 1.0, lk((2.9, 2.6, 3.8), (-0.6, 0.8, -0.6), 40)),
                       (D, lk((2.7, 2.4, 3.5), (-0.6, 0.8, -0.6), 40))])
    m, s3 = G.scene(cam, 10, 60)
    door = 0.13 * smooth(seg(u, t8, t8 + 1.0))
    G.ve_phong(m, s3, add, u, door=door, breath=1.0 - 0.6 * seg(u, t5, D))
    lv = 0.5 + 0.5 * seg(u, 0, D)
    G.dam_co(s3, u, lv, door=door)
    G.flush(img, m, s3)
    v = 0.12 + 0.86 * smooth(seg(u, 0.3, D - 1.0))
    G.thanh_do(img, 120, 1120, 640, v, [(0.2, "đau đầu"), (0.55, "lơ mơ"), (0.85, "mất ý thức")])
    G.chu_tren(img, "CO trong máu", u, 0.3, None, y=1200, size=40, width=400)
    G.chu_tren(img, "triệu chứng [giống cảm cúm]", u, 0.2, t3, y=380, size=72, width=1000)
    G.chu_tren(img, "người ngủ [không nhận ra]", u, t3, t8, y=380, size=76, width=1000)
    G.chu_tren(img, "hé cửa [vẫn không an toàn]", u, t8, None, y=380, size=72, width=1000)
    G.phu_de_khung(img, u, PD4)
