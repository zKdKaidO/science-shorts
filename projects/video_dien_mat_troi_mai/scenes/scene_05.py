from .helpers_b import (
    CX,
    DEAD,
    G,
    LOW,
    Ry,
    S,
    T,
    TOP,
    TOWN_X,
    add_glow,
    box_mesh,
    cam_path,
    chip,
    in_out_cubic,
    lk,
    math,
    out_cubic,
    planet,
    pop_in,
    ribbon,
    seg,
    turb_angle,
    water_level,
    wipe,
)


def khung5(img, add, u, D):
    kp = 1 - in_out_cubic(seg(u, 4.4, 5.2))                 # địa cầu
    if kp > 0.01:
        R = 330 * (1 + 0.04 * u)
        planet(img, CX, 920, R, spin=0.6 + 0.04 * u, a=kp)
        ke = seg(u, 1.0, 2.2) * kp * (0.75 + 0.25 * math.sin(u * 3))
        for i in range(7):
            add_glow(add, CX - 260 + 85 * i, 935 + 8 * math.sin(i), 150, (0.45 * ke, 0.18 * ke, 0.04 * ke))
        pop_in(img, chip("PACIFIC OCEAN", 38, fg=G.T_INK), CX, 520, u, 0.4, 4.6, a=kp)
        pop_in(img, chip("EL NIÑO: HOTTER, DRIER", 46, fg=G.T_HOT), CX, 1330, u, 1.2, 4.6, a=kp)
    if u <= 4.4:
        return None
    ka = in_out_cubic(seg(u, 4.4, 5.2))
    cam = cam_path(u, [(4.4, lk((0.6, 8.0, -11.0), (0.0, 0.5, -2.6), 40)),
                       (9.0, lk((1.0, 7.0, -10.0), (0.0, 0.5, -2.1), 40)),
                       (14.0, lk((0.8, 5.2, -7.6), (0.0, 0.5, -1.1), 40)),
                       (15.4, lk((5.6, 2.3, 7.4), (TOWN_X, 0.8, -0.4), 40)),
                       (D, lk((5.9, 2.4, 7.7), (TOWN_X, 0.8, -0.4), 40))])
    m, s3 = G.scene(cam, 8, 45)
    kn = seg(u, 13.6, 15.4)                                 # chiều tối dần để thấy đèn phố
    sky = G.mix((0.45, 0.62, 0.90), (0.06, 0.06, 0.14), kn)
    for zs in (-16.0, 16.0):                                # phông trời hai phía (máy nhìn ngược rồi xuôi dòng)
        m.draw(box_mesh((60.0, 30.0, 0.1), 0.0), xform=T((2.0, 6.0, zs)), color=tuple(sky), glow=0.9 - 0.75 * kn,
               alpha=ka)
    m.draw(G.valley_mesh(), color=G.C_ROCK, metal=0.05, alpha=ka)
    m.draw(G.stripes_mesh(), color=(0.85, 0.82, 0.74), alpha=ka * seg(u, 8.5, 10.0))
    m.draw(G.dam_mesh(), color=(0.74, 0.74, 0.72), metal=0.2, alpha=ka)
    m.draw(box_mesh((18.0, 0.1, 6.0), 0.0), xform=T((4.0, -0.05, 3.4)), color=tuple(G.mix(G.C_GRASS, (0.1, 0.12, 0.1),
                                                                                         kn)), alpha=ka)
    lv = water_level(u)
    m.draw(box_mesh((G.RES_W, 0.04, G.RES_D), 0.0), xform=T((0, lv, -G.RES_D / 2 - 0.25)), color=(0.10, 0.32, 0.72), metal=0.3,
           glow=0.05, alpha=0.92 * ka)
    kdl = seg(u, 10.6, 11.2)
    if kdl > 0:
        m.draw(box_mesh((G.RES_W, 0.012, G.RES_D), 0.0), xform=T((0, DEAD + 0.005, -G.RES_D / 2 - 0.25)),
               color=(1.3, 0.25, 0.2), glow=0.6, alpha=0.35 * kdl)
    ang = turb_angle(u)
    G.draw_turbine(m, T((0.0, 0.3, 0.85)) @ Ry(math.pi / 2) @ S(0.35), ang, a=ka)
    # nhiệt kế + cục nóng điều hoà bên bờ trái
    kt = seg(u, 5.0, 5.6)
    if kt > 0:
        tc = 30 + 9 * out_cubic(seg(u, 5.2, 8.0))
        G.draw_thermo(m, T((-1.25, 1.75, 0.0)) @ S(0.8), (tc - 0) / 42, G.C_HOT, a=kt)
        G.draw_ac(m, T((1.25, 2.11, 0.0)), u * (4 + 14 * seg(u, 5.4, 7.5)), a=kt)
    # phố
    if u > 13.0:
        m.draw(G.town_mesh(), xform=T((TOWN_X, 0, -0.6)), color=tuple(G.mix((0.7, 0.68, 0.65), (0.2, 0.2, 0.27), kn)),
               metal=0.15)
        for g, t_off in enumerate((15.7, 16.5, 17.3)):
            wm = G.town_windows(g)
            if wm is not None:
                a = kn * (1 - seg(u, t_off, t_off + 0.15))
                if a > 0.01:
                    m.draw(wm, xform=T((TOWN_X, 0, -0.6)), color=(1.3, 0.95, 0.5), glow=1.0, alpha=a)
    G.flush(img, m, s3)
    spd = 1 - seg(u, 9.5, 14.5)
    for i in range(24):                                     # nước xả sau tua bin
        f = (u * 1.4 + G.hsh(i, 71)) % 1.0
        p = (-0.2 + 0.4 * G.hsh(i, 72), 0.25 - 0.2 * f, 0.95 + 1.4 * f)
        s3.sphere(p, 0.04, G.C_HYDRO, a=ka * spd * (1 - f))
    if kt > 0:
        s3.glow(add, (1.25, 2.15, 0.2), 0.9, (0.35 * kt, 0.12 * kt, 0.05 * kt))
    if kdl > 0:
        s3.line((-G.RES_W / 2 + 0.6, DEAD, -0.24), (G.RES_W / 2 - 0.6, DEAD, -0.24), (1.4, 0.3, 0.25), px=5, a=kdl)

    G.chip_at(img, cam, (1.25, 2.6, 0.0), "HOTTER → MORE A/C", u, 5.6, 9.0, dy=-80, fg=G.T_HOT, size=38)
    G.chip_at(img, cam, (1.2, lv, -2.0), "DRIER → LESS WATER", u, 7.2, 9.2, dy=-90, fg=G.T_HYDRO, size=38)
    wipe(img, ribbon("SUMMER 2023", 60), CX, TOP, u, 9.2, 15.2)
    G.chip_at(img, cam, (-2.0, DEAD, -0.25), "DEAD LEVEL", u, 11.0, 15.0, dy=-60, fg=G.T_HOT, size=38)
    pop_in(img, chip("NORTHERN HYDRO SHORT ~5,000 MW", 40, fg=G.T_HYDRO), CX, LOW, u, 12.2, 15.2)
    pop_in(img, chip("ROLLING BLACKOUTS", 50, fg=G.T_HOT), CX, LOW, u, 15.6)
    return None
