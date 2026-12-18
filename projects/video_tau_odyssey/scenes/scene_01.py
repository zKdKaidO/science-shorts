from .helpers_a import (
    A_MINH_HOA,
    G,
    PD1,
    Rx,
    Ry,
    V_NASA,
    cam_path,
    impact_shake,
    lk,
    math,
    out_cubic,
    phu_de,
    phu_de_in,
    seg,
    smooth,
    wheel_state,
)


def khung1(img, add, u, D):
    # 3D: tàu nhìn xuyên, một bánh đỏ khựng lại (12.0 → D)
    t3 = 12.0
    if u > t3 - 0.4:
        cam = cam_path(u, [(t3 - 0.4, lk((2.6, 1.4, 10.0), (-0.2, -0.3, 0.0), 40)),
                           (D, lk((1.3, 0.7, 2.6), (0.0, 0.0, 0.0), 40))])
        m, s3 = G.scene(cam)
        G.space(m)
        cols, angs, gl = wheel_state(u, dead=[(2, 13.6)])
        X = Ry(0.35 + 0.05 * (u - t3)) @ Rx(0.12) @ G.BASE
        G.ve_tau(m, X, xray=smooth(seg(u, t3 + 0.4, t3 + 1.4)), wheels=cols, spin=angs, glow_wheel=gl)
        G.flush(img, m, s3)
        p = G.apply(X, G.WHEELS[2][0])
        if u > 13.6:
            s3.glow(add, p, 0.6 * (0.6 + 0.4 * math.sin(u * 9)), (0.5, 0.06, 0.05))

    # cảnh thật
    a1 = G.clip(img, "rim", u, -0.5, 4.8, toc=0.85, zoom=(1.0, 1.08))
    a2 = G.anh(img, "odyssey_minh_hoa.jpg", u, 4.5, 8.7, cx=0.62, cy=0.55, crop=0.55, z=(0.93, 1.03),
               pan=(-80, 0))
    a3 = G.clip(img, "mieng_ho", u, 8.4, 12.4, toc=0.5, zoom=(1.0, 1.06))
    G.toi_duoi(img, max(a1, a2, a3))
    G.nguon(img, V_NASA, max(a1, a3))
    G.nguon(img, A_MINH_HOA, a2)

    # số vòng (cùng kiểu phụ đề), phía trên
    if 6.6 < u < 12.2:                                  # số vòng chạy, từng chữ số đứng yên trong ô
        v = round((10000 + 90000 * out_cubic(seg(u, 6.7, 8.4))) / 100.0) * 100
        G.dem_so(img, u, 6.6, v, 7, "hơn", "vòng", 420, size=80, t1=12.2)
    if u > 15.2:
        phu_de_in(img, phu_de("Vì sao là [một chiếc bánh xe]?", 80), 540, 420, u, 15.2)
    G.phu_de_khung(img, u, PD1)
    return impact_shake(u, 13.6, 4.0)
