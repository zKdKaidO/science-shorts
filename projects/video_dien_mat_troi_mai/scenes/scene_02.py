from .helpers_a import (
    CX,
    G,
    LOW,
    Rx,
    Ry,
    Rz,
    T,
    TOP,
    TUR_X,
    WIRE,
    box_mesh,
    cam_path,
    chip,
    cylinder_mesh,
    lk,
    math,
    np,
    pop_in,
    ribbon,
    rotor_angle,
    seg,
    sphere_mesh,
    tube_along,
    wipe,
)


def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((8.4, 0.9, 2.9), (0.0, 0.3, -0.65), 40)),
                       (10.6, lk((7.9, 1.2, 3.3), (0.0, 0.3, -0.65), 40)),
                       (12.0, lk((-1.2, 3.0, 11.0), (-1.7, 0.0, 0.0), 40)),
                       (D, lk((-1.8, 3.2, 11.4), (-2.1, 0.1, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 40)
    ang = rotor_angle(u)
    spd = seg(u, 1.0, 2.6)
    X = T((0, 0, 0))
    G.draw_generator(m, X, ang, glow_coil=spd * (0.5 + 0.5 * math.sin(ang * 2) ** 2))
    m.draw(tube_along(WIRE, 0.03, 8), color=G.C_COPPER, metal=0.7)
    bulb = np.array([0.0, 1.05, -1.6])
    m.draw(sphere_mesh(0.22, 20), xform=T(bulb), color=tuple(G.mix((0.8, 0.82, 0.86), (1.6, 1.35, 0.7), spd)),
           glow=1.0 * spd, alpha=0.85)
    m.draw(cylinder_mesh(0.1, 0.16, 16), xform=T(bulb + (0, 0.25, 0)), color=(0.6, 0.6, 0.62), metal=0.6)
    # trục + tua bin (hiện khi máy quay ra xa)
    kt = seg(u, 10.6, 11.6)
    if kt > 0:
        m.draw(cylinder_mesh(0.08, -TUR_X - 0.3, 16), xform=T(((TUR_X - 0.3) / 2 + 0.15, 0, 0)) @ Rz(math.pi / 2),
               color=(0.7, 0.72, 0.76), metal=0.8, alpha=kt)
        wind = seg(u, 17.0, 17.4)
        if wind < 1:
            G.draw_turbine(m, T((TUR_X, 0, 0)), ang, a=kt * (1 - wind))
        if wind > 0:
            m.draw(G.blade3_mesh(), xform=T((TUR_X, 0, 0)) @ Rx(ang * 0.7) @ Ry(math.pi / 2), color=(0.92, 0.94, 0.96),
                   metal=0.3, alpha=wind)
        # lò hơi (chỉ ở pha hơi nước)
        kb = seg(u, 13.0, 13.4) * (1 - seg(u, 16.8, 17.2))
        if kb > 0:
            m.draw(box_mesh((1.0, 1.3, 1.0), 0.06), xform=T((-4.4, 0.0, 0.0)), color=(0.45, 0.42, 0.40), metal=0.3,
                   alpha=kb)
            m.draw(tube_along(np.array([(-3.9, 0.4, 0), (-3.6, 0.4, 0), (-3.3, 0.0, 0)]), 0.12, 10),
                   color=(0.6, 0.6, 0.62), metal=0.6, alpha=kb)
    G.flush(img, m, s3)
    # dòng điện chạy trong dây tới bóng đèn
    if spd > 0:
        for j in range(8):
            p = G.along(WIRE, (u * 0.6 * spd + j / 8))
            s3.sphere(p, 0.035, G.C_ELEC, a=spd)
        s3.glow(add, bulb, 1.4 * spd, (0.6 * spd, 0.5 * spd, 0.25 * spd))
    # động lực làm quay tua bin
    if kt > 0:
        ph_w = seg(u, 11.3, 11.7) * (1 - seg(u, 12.9, 13.2))
        ph_s = seg(u, 13.1, 13.5) * (1 - seg(u, 16.8, 17.1))
        ph_a = seg(u, 17.1, 17.5)
        for i in range(36):
            r = 0.2 + 0.6 * G.hsh(i, 3)
            th = 6.283 * G.hsh(i, 4)
            f = (u * 0.9 + G.hsh(i, 5)) % 1.0
            x = -4.0 + 2.0 * f
            p = (x, r * math.cos(th + f * 2), r * math.sin(th + f * 2))
            if ph_w > 0:
                s3.sphere(p, 0.05, G.C_HYDRO, a=ph_w * (1 - f) * 0.9)
            if ph_s > 0:
                s3.sphere(p, 0.07 + 0.08 * f, (0.95, 0.95, 0.97), a=ph_s * (1 - f) * 0.55)
            if ph_a > 0 and i % 2 == 0:
                s3.line(p, (x + 0.5, p[1], p[2]), G.C_WIND, px=3, a=ph_a * (1 - f) * 0.8)
        if ph_s > 0:
            fl = 0.8 + 0.2 * math.sin(u * 13)
            s3.glow(add, (-4.4, -0.75, 0.0), 1.2, (0.8 * ph_s * fl, 0.35 * ph_s * fl, 0.08 * ph_s))
    wipe(img, ribbon("EVERY PLANT SPINS A GENERATOR", 44), CX, TOP, u, 3.2, 10.6)
    G.chip_at(img, cam, (0.0, 0.0, 0.0), "SPINNING MAGNET", u, 6.3, 10.4, dy=0, dx=0, fg=G.T_HOT, size=38)
    G.chip_at(img, cam, (0.0, -1.0, 0.0), "COPPER COIL", u, 7.2, 10.4, dy=110, fg=G.T_GAS, size=38)
    G.chip_at(img, cam, bulb, "ELECTRICITY", u, 8.6, 10.4, dy=-120, fg=G.T_ELEC, size=38)
    wipe(img, ribbon("WHAT SPINS IT?", 56, color=(40, 90, 170)), CX, TOP, u, 11.0)
    pop_in(img, chip("WATER · HYDROPOWER", 46, fg=G.T_HYDRO), CX, LOW, u, 11.4, 13.0)
    pop_in(img, chip("STEAM / HOT GAS", 46, fg=G.T_GAS), CX, LOW - 90, u, 13.2, 16.9)
    pop_in(img, chip("COAL · GAS · BIOMASS · WASTE", 36, fg=G.T_COAL), CX, LOW, u, 13.6, 16.9)
    pop_in(img, chip("WIND", 50, fg=G.T_WIND), CX, LOW, u, 17.2)
    return None
