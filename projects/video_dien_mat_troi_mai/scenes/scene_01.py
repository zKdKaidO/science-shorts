from .helpers_a import (
    CX,
    G,
    LOW,
    ORDER,
    Rx,
    Ry,
    T,
    TOP,
    box_mesh,
    cam_path,
    chip,
    in_quad,
    lk,
    math,
    np,
    out_back,
    out_cubic,
    pop_in,
    ribbon,
    seg,
    sky_and_ground,
    wipe,
)


def khung1(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((1.2, 2.9, 5.2), (0.0, 1.6, 0.0), 40)),
                       (2.2, lk((1.3, 3.0, 5.6), (0.0, 1.5, 0.0), 40)),
                       (7.4, lk((0.8, 4.4, 10.2), (0.0, 1.0, -0.3), 40)),
                       (D, lk((1.3, 4.6, 10.0), (0.1, 1.0, -0.3), 40))])
    m, s3 = G.scene(cam, 8, 45)
    sky_and_ground(m)
    m.draw(box_mesh((16.0, 0.02, 1.4), 0.0), xform=T((0, 0.01, 1.9)), color=(0.25, 0.26, 0.28), metal=0.1)
    glints = []
    for k, i in enumerate(ORDER):
        G.draw_house(m, i)
        t0 = 2.6 + 0.55 * k
        fl = out_back(seg(u, t0, t0 + 0.55))
        a = seg(u, t0, t0 + 0.12)
        if a > 0:
            gl = 0.5 + 0.5 * math.sin(u * 2.2 + k) if u > t0 + 0.6 else 0.0
            gl *= seg(u, t0 + 0.5, t0 + 1.2)
            G.draw_panel(m, G.panel_X(i, fl), a=a, glint=0.6 * gl)
            glints.append((i, gl))
    # đồng xu rơi xuống từng mái
    for k, i in enumerate(ORDER):
        for c in range(3):
            t0 = 7.8 + 0.22 * k + 0.12 * c
            kf = seg(u, t0, t0 + 0.7)
            if kf <= 0 or u > 11.2:
                continue
            land = G.apply(G.panel_X(i), (-0.35 + 0.35 * c, 0.08, 0.0))
            y = land[1] + 4.5 * (1 - in_quad(kf))
            fade = 1 - seg(u, 10.4, 11.2)
            X = T((land[0], y, land[2])) @ Ry(u * 5 + c) @ Rx(math.pi / 2)
            m.draw(G.coin_mesh(), xform=X, color=G.C_GOLD, metal=0.9, glow=0.25, alpha=fade)
    G.flush(img, m, s3)
    sun = np.array([3.8, 6.4, -6.0])
    s3.glow(add, sun, 2.4, (1.0, 0.85, 0.5))
    for i, gl in glints:
        p = G.apply(G.panel_X(i), (0, 0, 0))
        s3.beam(add, sun, p, 0.06, (0.30 * gl, 0.24 * gl, 0.10 * gl))
        s3.glow(add, p, 0.5, (0.25 * gl, 0.22 * gl, 0.12 * gl))

    wipe(img, ribbon("SOLAR ON YOUR ROOF", 60), CX, TOP, u, 0.3, 10.6)
    pop_in(img, chip("FROM JAN 1, 2027", 44, fg=G.T_INK), CX, TOP + 125, u, 0.9, 10.6)
    pop_in(img, chip("HAI PHONG · QUANG NINH", 46, fg=G.T_HYDRO), CX, LOW, u, 3.0, 7.6)
    if u > 7.7:
        v = int(round(2 + 4 * out_cubic(seg(u, 8.0, 10.0))))
        pop_in(img, chip("%d MILLION VND / HOME" % v, 54, fg=G.T_SUN), CX, LOW, u, 7.8)
    wipe(img, ribbon("WHY THE ROOF?", 62, color=(40, 90, 170)), CX, TOP, u, 10.9)
    return None
