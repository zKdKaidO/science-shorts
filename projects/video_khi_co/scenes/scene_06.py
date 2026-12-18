from .helpers_b import (
    G,
    N_CB,
    N_MAY,
    PD6,
    T,
    cam_path,
    lk,
    seg,
    smooth,
    t,
    ve_pin_dien_hoa,
)


def khung6(img, add, u, D):
    t2, t3, t6, t8 = t(PD6, 2), t(PD6, 3), t(PD6, 6), t(PD6, 8)
    a0 = G.anh(img, "may_bao_co.jpg", u, -0.4, t2 + 0.2, cx=0.5, cy=0.45, z=(0.95, 1.08))
    a1 = G.anh(img, "cam_bien_co.jpg", u, t2, t3 + 0.3, cx=0.5, cy=0.5, z=(1.0, 1.12))
    if u > t3 - 0.3 and u < t8 + 0.3:
        cam = cam_path(u, [(t3, lk((0.4, 1.6, 3.6), (0.4, 0.1, 0), 40)), (t6, lk((1.2, 1.2, 3.2), (0.5, 0.1, 0), 40)),
                           (t8, lk((0.8, 1.5, 3.4), (0.5, 0.1, 0), 40))])
        ap = smooth(seg(u, t3 - 0.3, t3 + 0.2)) * (1 - smooth(seg(u, t8 - 0.2, t8 + 0.3)))
        m, s3 = G.scene(cam, 4, 30)
        lv = 0.25 + 0.75 * smooth(seg(u, t6, t(PD6, 7) + 0.6))
        ve_pin_dien_hoa(m, s3, add, u, ap, lv)
        G.flush(img, m, s3)
        x, y, _ = cam.p((1.35, 0.0, 0))
        G.gauge(img, min(x + 150, 930), y, 100, 0.1 + 0.85 * lv, "dòng điện", red_from=0.75, a=ap)
        G.nhan(img, cam, (0, 0.38, 0.6), "điện cực", u, t(PD6, 4), t6, dx=-150, dy=0, a=ap)
    if u >= t8 - 0.3:
        cam = cam_path(u, [(t8, lk((0.0, 0.1, 1.9), (0, 0, 0), 40)), (D, lk((0.4, 0.2, 2.3), (0, 0, 0), 40))])
        aa = smooth(seg(u, t8 - 0.3, t8 + 0.3))
        m, s3 = G.scene(cam, 3, 30)
        G.ve_may_bao(m, s3, add, T((0, 0, 0)), u, a=aa, alarm=1.0)
        G.flush(img, m, s3)
        x, y, _ = cam.p((0, 0, 0))
        G.song_coi(img, x, y, u, t8, a=aa, r0=220, r1=520)
    G.toi_duoi(img, 0.6 + 0.4 * max(a0, a1))
    G.nguon(img, N_MAY, a0)
    G.nguon(img, N_CB, a1)
    G.chu_tren(img, "cảm biến [điện hoá]", u, t2, t6, y=380)
    G.chu_tren(img, "CO nhiều, [dòng điện lớn]", u, t6, t8, y=380, size=74, width=1000)
    G.chu_tren(img, "vượt ngưỡng: [hú còi]", u, t8, None, y=380)
    G.phu_de_khung(img, u, PD6)
