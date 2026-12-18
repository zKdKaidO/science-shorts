from .helpers_b import (
    AXES,
    G,
    PD4,
    Rx,
    Ry,
    Rz,
    S,
    cam_path,
    impact_shake,
    lk,
    math,
    np,
    out_back,
    phu_de,
    phu_de_in,
    seg,
    smooth,
    wheel_state,
)


def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((2.6, 2.0, 10.0), (-0.2, -0.2, 0.0), 38)),
                       (7.0, lk((2.2, 1.8, 8.4), (-0.2, -0.1, 0.0), 38)),
                       (8.0, lk((1.2, 1.0, 2.9), (0.0, 0.0, 0.0), 38)),
                       (D, lk((0.9, 1.2, 2.6), (0.0, 0.0, 0.0), 38))])
    m, s3 = G.scene(cam)
    G.space(m)
    # lắc thử quanh từng trục (1.0–6.5), cuối khung chao đảo vì thiếu bánh
    rot = np.eye(4, dtype=np.float32)
    for k, (ax, _) in enumerate(AXES):
        t0 = 1.2 + 1.8 * k
        w = math.sin(math.pi * seg(u, t0, t0 + 1.6)) * 0.35
        rot = rot @ G.R_axis(ax, w)
    wob = smooth(seg(u, 14.8, 15.6))
    rot = rot @ Rx(0.10 * wob * math.sin(u * 2.3)) @ Rz(0.08 * wob * math.sin(u * 1.7 + 1))
    X = rot @ Ry(0.5) @ Rx(0.1) @ G.BASE
    cols, angs, gl = wheel_state(u, spin_speed=(6, 6, 6, 3), dead=[(3, 11.0), (2, 13.3)])
    xr = smooth(seg(u, 7.0, 8.0))
    G.ve_tau(m, X, a=1.0, xray=xr, wheels=cols, spin=angs, glow_wheel=gl)
    # ba trục
    for k, (ax, col) in enumerate(AXES):
        t0 = 0.8 + 1.8 * k
        a = smooth(seg(u, t0, t0 + 0.4)) * (1 - smooth(seg(u, 7.0, 7.6)))
        if a > 0.01:
            M = G.align_y(ax) @ S(out_back(seg(u, t0, t0 + 0.6)) + 1e-3)
            m.draw(G.axis_arrow(1.9), xform=M, color=col, glow=0.5, alpha=a)
    G.flush(img, m, s3)
    for i in (3, 2):
        td = 11.0 if i == 3 else 13.3
        if u > td:
            s3.glow(add, G.apply(X, G.WHEELS[i][0]), 0.5 * (0.6 + 0.4 * math.sin(u * 9)), (0.5, 0.06, 0.05))
    if u > 8.0:
        for i in range(4):
            G.nhan(img, cam, G.apply(X, G.WHEELS[i][0]), str(i + 1), u, 8.2 + 0.3 * i, None, dy=-70, size=46)
    # đếm bánh còn tốt
    if u > 8.0:
        n = 4 - (u > 11.0) - (u > 13.3)
        tt = {4: 8.2, 3: 11.0, 2: 13.3}[n]
        phu_de_in(img, phu_de("còn [%d] bánh" % n, 96), 540, 430, u, tt)
    elif u > 0.8:
        phu_de_in(img, phu_de("[3] chiều cần [3] bánh", 88), 540, 430, u, 0.8, 7.2)
    G.phu_de_khung(img, u, PD4)
    return impact_shake(u, 13.3, 5.0)
