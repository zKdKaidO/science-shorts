from .helpers_a import (
    G,
    N_KAZAN,
    PD4,
    S,
    T,
    arrow3d,
    cam_path,
    impact_shake,
    lk,
    math,
    np,
    out_back,
    out_cubic,
    seg,
    smooth,
    sphere_mesh,
    t,
)


def khung4(img, add, u, D):
    t0 = 0.25                                             # bén lửa
    t_p = t(PD4, 2)
    t_win = t(PD4, 4)
    t_wall = t(PD4, 5)
    t_end = t(PD4, 6)
    cam = cam_path(u, [(0.0, lk((3.6, 2.8, 4.6), (0.0, 0.9, -0.9), 44)),
                       (t_wall, lk((4.4, 3.4, 6.0), (-0.2, 1.0, -1.0), 44)),
                       (D, lk((5.0, 3.8, 7.0), (-0.3, 1.0, -1.2), 46))])
    m, s3 = G.scene(cam, 12, 70)
    R = 3.4 * out_cubic(seg(u, t0, t0 + 1.6))             # mặt lửa lan (chiếu chậm)
    burn = smooth(seg(u, t0 + 0.3, t0 + 1.6))
    wall = 0.55 * out_cubic(seg(u, t_wall, t_wall + 1.2))
    G.ve_bep(m, gas_h=1.4, gas_a=1 - burn, u=u, valve_open=1.0, wall_tilt=wall,
             window_open=out_back(seg(u, t_win, t_win + 0.5)), flame_tint=0.6 * burn * (1 - 0.7 * seg(u, t_wall, D)))
    sw = np.array(G.SWITCH_POS)
    if u > t0 and u < t_end + 1.0:
        fade = 1 - seg(u, t_wall + 0.6, t_end + 1.0)
        m.draw(sphere_mesh(1.0, 28), xform=T(tuple(sw)) @ S(max(0.01, R)), color=G.C_FIRE, glow=0.9,
               alpha=0.16 * fade)
        m.draw(sphere_mesh(1.0, 28), xform=T(tuple(sw)) @ S(max(0.01, R * 0.7)), color=(1.5, 0.9, 0.3), glow=1.0,
               alpha=0.10 * fade)
    if u > t_p:                                           # mũi tên áp suất ra tường
        ka = smooth(seg(u, t_p, t_p + 0.5)) * (1 - seg(u, t_end, t_end + 0.6))
        c = np.array((0.0, 1.0, -0.8))
        for d in [(0, 0, -1), (-1, 0, 0), (-0.7, 0, -0.7), (0, 1, 0), (0.7, 0, -0.7), (-1, 0.4, 0.2)]:
            d = np.asarray(d, float) / np.linalg.norm(d)
            L = 0.6 + 0.35 * math.sin(u * 6 + d[0] * 3)
            m.draw(arrow3d(tuple(c + d * 0.5), tuple(c + d * (0.5 + L)), 0.05, 0.22, 0.13), color=(1.4, 0.35, 0.2),
                   glow=0.6, alpha=ka)
    G.flush(img, m, s3)
    if t0 < u < t_wall + 1.5:
        s3.glow(add, tuple(sw), 0.8 * (1 - seg(u, t0 + 1.0, t_wall + 1.5)), (0.7, 0.35, 0.1))
        s3.flush(img)
    # kết bằng ảnh thật: nhà sập sau nổ gas
    a1 = G.anh(img, "no_kazan.jpg", u, t_end - 0.1, D + 0.5, cx=0.35, cy=0.5, z=(1.08, 0.96))
    G.toi_duoi(img, 0.6 + 0.4 * a1)
    G.nguon(img, N_KAZAN, a1)
    G.chu_tren(img, "khí nóng [giãn nở đột ngột]", u, t_p, t_win)
    G.chu_tren(img, "áp suất [xô đổ tường]", u, t_win, t_end)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, t0 + 0.1, 10.0) if u < t_wall else impact_shake(u, t_wall, 12.0)
