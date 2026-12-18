from .helpers_a import (
    BARS,
    BT,
    BX0,
    CX,
    G,
    LK,
    LOW,
    NUC_T,
    Rx,
    Ry,
    Rz,
    S,
    T,
    TOP,
    box_mesh,
    cam_path,
    chip,
    impact_shake,
    lk,
    math,
    out_cubic,
    pop_in,
    ribbon,
    row_y,
    seg,
    sphere_mesh,
    wipe,
)


def khung3(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 2.5, 10.4), (-0.15, 1.95, 0.0), 40)),
                       (D, lk((0.5, 2.7, 10.0), (-0.1, 1.9, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 45)
    m.draw(box_mesh((0.06, 4.6, 0.5), 0.0), xform=T((BX0 - 0.03, 1.45, 0)), color=(0.6, 0.62, 0.7), metal=0.4)
    ends = []
    for k, (pct, lab, col, tc, t0) in enumerate(BARS):
        L = pct * LK * out_cubic(seg(u, t0, t0 + 1.1))
        y = row_y(k)
        ends.append(L)
        if L > 0.002:
            m.draw(box_mesh((1.0, BT, BT), 0.03), xform=T((BX0 + L / 2, y, 0)) @ S((L, 1, 1)), color=col, metal=0.25,
                   glow=0.15)
    ic = [seg(u, t0 - 0.2, t0 + 0.3) for (_, _, _, _, t0) in BARS]
    IX = BX0 - 0.45
    if ic[0] > 0:
        m.draw(G.icon_coal(), xform=T((IX, row_y(0) - 0.2, 0)) @ S(0.75), color=(0.42, 0.42, 0.46), metal=0.3, alpha=ic[0])
    if ic[1] > 0:
        m.draw(G.icon_dam(), xform=T((IX, row_y(1) - 0.2, 0)) @ S(0.8), color=(0.7, 0.72, 0.75), metal=0.2, alpha=ic[1])
        m.draw(box_mesh((0.45, 0.22, 0.25), 0.0), xform=T((IX, row_y(1) - 0.08, -0.22)), color=G.C_WATER, metal=0.6,
               alpha=0.85 * ic[1])
    if ic[2] > 0:
        G.draw_panel(m, T((IX - 0.05, row_y(2) - 0.08, 0.1)) @ Rx(0.6) @ S(0.3), a=ic[2], glint=0.3)
        m.draw(G.blade3_mesh(), xform=T((IX + 0.2, row_y(2) + 0.12, -0.05)) @ Rz(u * 2.0) @ S(0.16),
               color=(0.95, 0.96, 0.98), alpha=ic[2])
    if ic[3] > 0:
        fl = 1 + 0.12 * math.sin(u * 11)
        m.draw(sphere_mesh(0.11, 16), xform=T((IX, row_y(3), 0)) @ S((1, 1.6 * fl, 1)), color=(1.4, 0.7, 0.25),
               glow=1.0, alpha=ic[3])
    if ic[4] > 0:
        m.draw(G.icon_pylon(), xform=T((IX, row_y(4) - 0.25, 0)) @ S(0.7), color=(0.80, 0.75, 0.95), metal=0.5,
               alpha=ic[4])
    kn = seg(u, NUC_T, NUC_T + 0.6)
    yn = row_y(5)
    if kn > 0:
        m.draw(box_mesh((0.9, BT, BT), 0.0), xform=T((BX0 + 0.45, yn, 0)), color=(0.8, 0.85, 0.95), wire=True,
               alpha=0.6 * kn)
        m.draw(G.atom_mesh(), xform=T((IX, yn, 0.0)) @ Ry(u * 0.8) @ S(0.7), color=(0.6, 0.9, 0.7), glow=0.3, alpha=kn)
    G.flush(img, m, s3)
    if ic[0] > 0:                                   # khói than
        for i in range(6):
            f = (u * 0.35 + i / 6) % 1.0
            s3.sphere((IX + 0.12 + 0.06 * math.sin(i + u), row_y(0) + 0.25 + 0.6 * f, 0.0), 0.04 + 0.08 * f,
                      (0.55, 0.55, 0.58), a=0.5 * (1 - f) * ic[0])
    if ic[3] > 0:
        s3.glow(add, (IX, row_y(3), 0), 0.6, (0.5 * ic[3], 0.22 * ic[3], 0.05 * ic[3]))

    wipe(img, ribbon("VIETNAM'S POWER · JAN–OCT 2025", 46), CX, TOP, u, 0.3)
    pop_in(img, chip("SOURCE: EVN", 32, fg=G.T_INK), CX, LOW + 20, u, 1.0)
    for k, (pct, lab, col, tc, t0) in enumerate(BARS):
        G.chip_at(img, cam, (BX0 + 0.9, row_y(k) + BT / 2, 0.0), lab, u, t0 + 0.3, dy=-38, fg=tc, size=36, ymin=420)
    G.chip_at(img, cam, (BX0 + 0.9, yn + BT / 2, 0.0), "NUCLEAR: NOT YET", u, NUC_T + 0.3, dy=-38, fg=(40, 130, 80),
              size=36)
    return impact_shake(u, 3.0, 2.5)
