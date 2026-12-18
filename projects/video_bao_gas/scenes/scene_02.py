from .helpers_a import (
    G,
    N_BINH_BEP,
    PD2,
    cam_path,
    lk,
    seg,
    smooth,
    t,
    ve_binh_cat,
)


def khung2(img, add, u, D):
    t_open = t(PD2, 2)
    t_heavy = t(PD2, 4)
    cam = cam_path(u, [(0.0, lk((1.55, 0.95, -0.35), (0.5, 0.32, -1.62), 34)),
                       (t_heavy - 0.3, lk((1.75, 1.05, -0.15), (0.45, 0.35, -1.55), 36)),
                       (t_heavy + 2.0, lk((2.7, 2.4, 3.4), (-0.1, 0.4, -0.6), 40)),
                       (D, lk((2.3, 1.9, 3.0), (-0.2, 0.3, -0.7), 40))])
    m, s3 = G.scene(cam, 10, 60)
    gas_h = 0.26 * smooth(seg(u, t_heavy, D - 1.0))
    G.ve_bep(m, gas_h=gas_h, gas_a=smooth(seg(u, t_heavy, t_heavy + 1.2)), u=u, hide_back=0.0,
             valve_open=1.0 if u > t_open else 0.0)
    ve_binh_cat(m, s3, add, u, 1.0 - smooth(seg(u, t_heavy + 0.8, t_heavy + 1.8)), t_open)
    G.flush(img, m, s3)
    if t_open < u < t_heavy + 0.5:
        G.nhan(img, cam, (G.CYL_POS[0], 0.25, G.CYL_POS[2]), "gas [lỏng]", u, t(PD2, 1), t_heavy + 0.5, dx=-200,
               dy=0)
        G.nhan(img, cam, (G.CYL_POS[0], 0.5, G.CYL_POS[2]), "[hơi] gas", u, t(PD2, 1) + 0.3, t_heavy + 0.5,
               dx=-200, dy=-30)

    a0 = G.anh(img, "binh_gas_trong_bep.jpg", u, -0.4, t(PD2, 2) + 0.2, cx=0.5, cy=0.5, z=(0.95, 1.08))
    G.toi_duoi(img, 0.5 + 0.5 * a0)
    G.nguon(img, N_BINH_BEP, a0)

    G.chu_tren(img, "1 lít lỏng ≈ [250 lít khí]", u, t(PD2, 3), t_heavy)
    G.chu_tren(img, "propan [nặng gấp 1,5]", u, t_heavy, t(PD2, 7), y=340, size=60)
    G.chu_tren(img, "butan [nặng gấp 2]", u, t_heavy + 0.5, t(PD2, 7), y=445, size=60)
    G.chu_tren(img, "lần không khí", u, t_heavy + 0.9, t(PD2, 7), y=540, size=44)
    G.chu_tren(img, "[vũng nước] vô hình", u, t(PD2, 7), None, y=400, size=92)
    G.phu_de_khung(img, u, PD2)
