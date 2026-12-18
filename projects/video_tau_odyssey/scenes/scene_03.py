from .helpers_a import (
    G,
    PD3,
    Rx,
    Ry,
    T,
    V_NASA,
    cam_path,
    formula_card,
    lk,
    np,
    pop_in,
    seg,
    smooth,
)


def khung3(img, add, u, D):
    t_spin = 8.0                       # bánh tăng tốc
    cam = cam_path(u, [(1.6, lk((2.0, 1.6, 10.0), (-0.3, -0.2, 0.0), 38)),
                       (5.2, lk((1.6, 1.2, 6.4), (-0.2, -0.1, 0.0), 38)),
                       (D, lk((1.4, 1.4, 5.8), (-0.1, -0.1, 0.0), 38))])
    m, s3 = G.scene(cam)
    G.space(m)
    # bánh số 2 (trục y của thân tàu): bánh tăng tốc → thân quay ngược quanh CÙNG trục đó
    w_ang = 4.0 * u + 22.0 * max(0.0, u - t_spin - 1.25) * smooth(seg(u, t_spin, t_spin + 2.5))
    ship = -0.42 * smooth(seg(u, t_spin + 0.4, D - 0.6))          # thân xoay ngược, chậm
    X0 = Ry(0.5) @ Rx(0.1) @ G.BASE
    aw = X0[:3, :3] @ np.array([0.0, 1.0, 0.0])                   # trục bánh trong hệ thế giới
    X = G.R_axis(aw, ship) @ X0
    cols = [G.mix(G.C_OK, (0.3, 0.4, 0.45), 0.6)] * 4
    cols[1] = G.C_OK
    gl = [0.1, 0.35 + 0.4 * seg(u, t_spin, t_spin + 2.5), 0.1, 0.1]
    G.ve_tau(m, X, xray=smooth(seg(u, 5.2, 6.4)), wheels=cols, spin=[2.0 * u, w_ang, 2.0 * u, 0.0], glow_wheel=gl)
    pw = G.apply(X, G.WHEELS[1][0])
    if u > t_spin:
        ve_a = smooth(seg(u, t_spin, t_spin + 0.6))
        G.ve_cung(m, X @ T(G.WHEELS[1][0]), (0, 1, 0), w_ang * 0.15, G.C_SPIN, R=0.32, a=ve_a)
    if u > t_spin + 1.6:
        G.ve_cung(m, np.eye(4, dtype=np.float32), aw, ship * 2.0, G.C_SHIP, R=2.0,
                  a=smooth(seg(u, t_spin + 1.6, t_spin + 2.4)), flip=True)
    G.flush(img, m, s3)
    G.nhan(img, cam, G.apply(X, G.WHEELS[1][0]), "bánh đà", u, 6.2, None, dy=-110, dx=-60)

    a1 = G.clip(img, "mau_den", u, -0.5, 2.6, toc=0.45, zoom=(1.0, 1.03))
    G.toi_duoi(img, 0.6 + 0.4 * a1)
    G.nguon(img, V_NASA, a1)
    if u > 13.9:
        pop_in(img, formula_card("L = Iω", 70, "mômen động lượng không đổi"), 540, 450, u, 14.0)
    G.phu_de_khung(img, u, PD3)
