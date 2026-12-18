from .helpers_b import (
    AC_PATH,
    CX,
    DC_PATH,
    G,
    INV,
    JUNC,
    LAMP,
    LOW,
    N_TOP,
    P_BOT,
    RET_PATH,
    Rx,
    S,
    T,
    TOP,
    box_mesh,
    cam_path,
    chip,
    cylinder_mesh,
    formula_card,
    in_out_cubic,
    lk,
    math,
    np,
    photon_events,
    pop_in,
    ribbon,
    seg,
    sphere_mesh,
    tube_along,
    wipe,
)


def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.9, 4.2, 7.0), (0.0, 0.2, 0.0), 40)),
                       (2.4, lk((0.6, 2.6, 7.4), (0.0, 0.1, 0.0), 40)),
                       (3.6, lk((0.3, 1.3, 8.0), (0.1, 0.0, 0.0), 40)),
                       (9.9, lk((0.6, 1.4, 8.4), (0.3, 0.05, 0.0), 40)),
                       (11.3, lk((3.6, 1.7, 9.6), (3.5, 0.5, 0.0), 40)),
                       (D, lk((3.8, 1.8, 9.9), (3.6, 0.5, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 40)
    kx = in_out_cubic(seg(u, 2.6, 3.4))                    # tấm pin → lát cắt
    if kx < 1:
        G.draw_panel(m, T((0, 0, 0)) @ Rx(0.35) @ S(1.9), a=1 - kx, glint=0.4 + 0.3 * math.sin(u * 2))
    if kx > 0:
        m.draw(box_mesh((3.2, N_TOP - JUNC, 1.2), 0.0), xform=T((0, (N_TOP + JUNC) / 2, 0)), color=(0.30, 0.45, 0.85),
               metal=0.3, alpha=0.55 * kx)
        m.draw(box_mesh((3.2, JUNC - P_BOT, 1.2), 0.0), xform=T((0, (JUNC + P_BOT) / 2, 0)), color=(0.85, 0.42, 0.42),
               metal=0.3, alpha=0.55 * kx)
        kj = 0.4 + 0.6 * seg(u, 6.4, 7.0) * (0.75 + 0.25 * math.sin(u * 6))
        m.draw(box_mesh((3.22, 0.035, 1.22), 0.0), xform=T((0, JUNC, 0)), color=(1.3, 1.25, 0.9), glow=kj, alpha=kx)
        for i in range(6):
            m.draw(box_mesh((0.06, 0.03, 1.22), 0.0), xform=T((-1.35 + 0.54 * i, N_TOP + 0.015, 0)), color=G.C_FRAME,
                   metal=0.8, alpha=kx)
        m.draw(box_mesh((3.2, 0.05, 1.2), 0.0), xform=T((0, P_BOT - 0.025, 0)), color=G.C_FRAME, metal=0.8, alpha=kx)
    kw = seg(u, 9.6, 10.4)
    if kw > 0:
        for P in (DC_PATH, AC_PATH, RET_PATH):
            m.draw(tube_along(P, 0.03, 8), color=G.C_COPPER, metal=0.7, alpha=kw)
        m.draw(box_mesh((0.95, 0.7, 0.55), 0.06), xform=T(INV), color=(0.30, 0.33, 0.40), metal=0.5, alpha=kw)
        kl = seg(u, 12.6, 13.4)
        m.draw(sphere_mesh(0.22, 20), xform=T(LAMP), color=tuple(G.mix((0.8, 0.82, 0.86), (1.6, 1.35, 0.7), kl)),
               glow=kl, alpha=0.85 * kw)
        m.draw(cylinder_mesh(0.1, 0.16, 16), xform=T(LAMP + (0, 0.25, 0)), color=(0.6, 0.6, 0.62), metal=0.6, alpha=kw)
    G.flush(img, m, s3)
    if kx < 1:
        s3.glow(add, (2.5, 5.0, -3.0), 2.0 * (1 - kx), (0.9, 0.75, 0.4))
    # photon rơi xuống, sinh cặp electron – lỗ trống
    kd = seg(u, 6.4, 7.0)
    for x, z, ta, ya in photon_events(u):
        if u < ta:
            f = 1 - (ta - u) / 0.6
            p = (x - 0.5 * (1 - f), ya + 3.0 * (1 - f), z)
            s3.sphere(p, 0.05, (1.4, 1.1, 0.4))
            s3.glow(add, p, 0.35, (0.5, 0.4, 0.1))
            s3.line(p, (p[0] - 0.25, p[1] + 1.5 * 0.25 * 2, p[2]), (1.2, 1.0, 0.4), px=3, a=0.6)
            continue
        life = u - ta
        if life > 2.4:
            continue
        if life < 0.25:
            s3.glow(add, (x, ya, z), 0.6, (0.6 * (1 - life * 4), 0.5 * (1 - life * 4), 0.15))
        jig = 0.03 * math.sin(u * 9 + x * 7)
        ke = kd * in_out_cubic(seg(life, 0.1, 1.1))
        ae = 1 - seg(life, 1.8, 2.4)
        s3.sphere((x + jig, ya + (N_TOP + 0.02 - ya) * ke, z), 0.06, G.C_ELEC, a=ae)
        s3.sphere((x - jig, ya + (P_BOT + 0.05 - ya) * ke, z), 0.06, G.C_HOLE, a=ae)
    if kw > 0:                                              # dòng một chiều trước biến tần, xoay chiều sau
        for j in range(7):
            s3.sphere(G.along(DC_PATH, (u * 0.35 + j / 7)), 0.04, G.C_ELEC, a=kw)
        ka = seg(u, 11.4, 12.0)
        for j in range(6):
            s0 = j / 6 + 0.04 * math.sin(u * 8)
            s3.sphere(G.along(AC_PATH, s0 * 0.98), 0.04, G.C_ELEC, a=kw * ka)
        # đồ thị nhỏ: thẳng (DC) → sin (AC)
        y0 = 2.25
        s3.strip(np.array([(2.05 + 0.7 * t, y0, 0.0) for t in np.linspace(0, 1, 2)]), (1.2, 1.0, 0.4), px=5, a=kw)
        if ka > 0:
            pts = [(3.85 + 1.0 * t, y0 + 0.2 * math.sin(6.283 * (2 * t) - u * 6), 0.0) for t in np.linspace(0, 1, 80)]
            s3.strip(np.array(pts), (1.2, 1.0, 0.4), px=5, a=ka)
        kl = seg(u, 12.6, 13.4)
        if kl > 0:
            s3.glow(add, LAMP, 1.5 * kl, (0.6 * kl, 0.5 * kl, 0.25 * kl))

    wipe(img, ribbon("NO SPINNING PARTS", 60), CX, TOP, u, 0.4, 9.8)
    G.chip_at(img, cam, (-0.6, N_TOP + 0.5, 0.6), "SILICON", u, 3.8, 5.0, dy=-40, fg=G.T_INK, size=38)
    G.chip_at(img, cam, (-0.6, N_TOP + 0.5, 0.6), "LIGHT FREES ELECTRONS", u, 5.1, 9.6, dy=-40, fg=G.T_ELEC, size=38)
    G.chip_at(img, cam, (1.2, JUNC, 0.6), "P–N JUNCTION", u, 6.7, 9.6, dy=0, dx=60, fg=G.T_SUN, size=36)
    pop_in(img, formula_card("E = hf", 56, "photon energy"), CX, LOW, u, 4.2, 9.0)
    G.chip_at(img, cam, INV, "INVERTER", u, 10.6, dy=110, fg=G.T_INK, size=38)
    pop_in(img, chip("DC → AC", 56, fg=G.T_ELEC), CX, LOW, u, 11.4)
    wipe(img, ribbon("READY FOR YOUR SOCKET", 54, color=(40, 90, 170)), CX, TOP, u, 13.4)
    return None
