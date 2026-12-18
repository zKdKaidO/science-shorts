from .helpers_b import (
    G,
    PD5,
    Rx,
    Ry,
    Rz,
    S,
    T,
    big_tank,
    box_mesh,
    cam_path,
    gauge_parts,
    impact_shake,
    jerry_parts,
    lk,
    math,
    np,
    phu_de,
    phu_de_in,
    seg,
    smooth,
    sphere_mesh,
    wheel_state,
)


def khung5(img, add, u, D):
    if u < 9.6:                                         # tàu + động cơ đẩy, rồi lộ bình
        cam = cam_path(u, [(0.0, lk((-1.4, -0.4, 4.2), (0.2, -0.3, 0.0), 40)),
                           (5.8, lk((2.4, 1.4, 9.0), (-0.2, -0.2, 0.0), 40)),
                           (9.6, lk((1.0, 0.7, 2.4), (0.0, 0.0, 0.0), 40))])
        m, s3 = G.scene(cam)
        G.space(m, mars_pos=(16.0, -22.0, -55.0))
        turn = 0.25 * smooth(seg(u, 1.0, 6.0))
        X = Ry(0.4 + turn) @ Rx(0.1) @ G.BASE
        cols, angs, gl = wheel_state(u, spin_speed=(6, 6, 0, 0), dead=[(3, -9), (2, -9)])
        fuel = 0.55 - 0.45 * smooth(seg(u, 6.6, 9.4))
        G.ve_tau(m, X, xray=smooth(seg(u, 6.4, 7.4)), wheels=cols, spin=angs, glow_wheel=gl,
                 tank=smooth(seg(u, 6.6, 7.4)), fuel=fuel)
        G.flush(img, m, s3)
        for k, (i, t0) in enumerate([(0, 1.2), (2, 2.4), (0, 3.6), (1, 4.8)]):
            pf = seg(u, t0, t0 + 0.7)
            if 0 < pf < 1:
                a = math.sin(math.pi * pf)
                p0 = G.nozzle_world(X, i, 0.0)
                p1 = G.nozzle_world(X, i, 0.9)
                s3.beam(add, p0, p1, 0.12, (0.9 * a, 0.7 * a, 0.45 * a))
                s3.glow(add, p0, 0.35, (1.0 * a, 0.8 * a, 0.5 * a))
        G.nhan(img, cam, G.nozzle_world(X, 0, 0.0), "động cơ đẩy", u, 1.2, 6.2, dy=80)
        if u > 7.0:
            G.nhan(img, cam, G.apply(X, (0, -0.02, 0)), "hydrazine", u, 7.2, None, dy=-120, size=40)
    elif u < 18.8:                                      # so sánh: bình xăng xe máy | bình trong không trọng lượng
        cam = cam_path(u, [(9.6, lk((0.0, 1.2, 7.2), (0.0, 0.0, 0.0), 38)),
                           (18.8, lk((0.4, 1.0, 6.6), (0.0, 0.0, 0.0), 38))])
        m, s3 = G.scene(cam)
        G.space(m, mars=False)
        shell, liquid, flt, rod = jerry_parts()
        XL = T((-1.1, -0.3, 0)) @ Ry(0.35)
        m.draw(liquid, xform=XL @ T((0, -0.2, 0)), color=(1.1, 0.75, 0.25), glow=0.25, alpha=0.9)
        bob = 0.02 * math.sin(u * 2.0)
        m.draw(flt, xform=XL @ T((0.2, 0.05 + bob, 0)), color=(0.9, 0.2, 0.2), metal=0.3)
        m.draw(rod, xform=XL @ T((0.2, 0.4 + bob, 0)), color=(0.8, 0.8, 0.85), metal=0.8)
        m.draw(shell, xform=XL, color=(0.75, 0.15, 0.12), metal=0.4, alpha=0.3)
        XR = T((1.2, 0.75, 0))
        for i in range(26):                                 # giọt lơ lửng, trôi chậm
            ph = 2 * math.pi * G.hsh(i, 1)
            r = 0.75 * G.hsh(i, 2) ** 0.5
            th = math.acos(2 * G.hsh(i, 3) - 1)
            base = np.array([math.sin(th) * math.cos(ph), math.cos(th), math.sin(th) * math.sin(ph)]) * r
            drift = 0.08 * np.array([math.sin(u * 0.7 + i), math.sin(u * 0.5 + 2 * i), math.cos(u * 0.6 + i)])
            rr = 0.05 + 0.09 * G.hsh(i, 4)
            m.draw(sphere_mesh(1.0, 16), xform=XR @ T(base + drift) @ S(rr), color=G.C_FUEL, glow=0.35)
        m.draw(big_tank(), xform=XR @ S(0.98), color=(0.85, 0.9, 1.0), metal=0.6, alpha=0.22)
        G.flush(img, m, s3)
        G.nhan(img, cam, (-1.1, 0.5, 0), "trên mặt đất", u, 10.0, None, dy=-120, size=40)
        G.nhan(img, cam, (1.25, 1.9, 0), "không trọng lượng", u, 12.0, None, dy=-80, size=40)
        if u > 15.4:
            phu_de_in(img, phu_de("[không có] đồng hồ nhiên liệu", 80), 540, 430, u, 15.4)
    else:                                               # đồng hồ áp suất tụt
        cam = cam_path(u, [(18.8, lk((0.0, 0.0, 6.4), (0.0, 0.0, 0.0), 38)),
                           (D, lk((0.3, 0.2, 5.2), (0.0, -0.1, 0.0), 38))])
        m, s3 = G.scene(cam)
        G.space(m, mars=False)
        face, rim, needle, hub, red = gauge_parts()
        F = Rx(math.pi / 2)
        m.draw(face, xform=F, color=(0.92, 0.92, 0.95), metal=0.1)
        m.draw(rim, xform=F, color=(0.6, 0.62, 0.68), metal=0.9)
        for k in range(11):                                 # vạch chia, 3 vạch cuối đỏ
            ang = math.radians(225 - 27 * k)
            c = (1.2, 0.2, 0.2) if k < 3 else (0.15, 0.15, 0.18)
            m.draw(box_mesh((0.04, 0.16, 0.02), 0.0),
                   xform=Rz(ang - math.pi / 2) @ T((0, 0.72, 0.06)), color=c)
        p = smooth(seg(u, 19.6, 21.6))
        ang = math.radians(150 - 120 * p + 3 * math.sin(u * 13) * p)   # từ vùng giữa xuống vùng đỏ
        m.draw(needle, xform=Rz(ang - math.pi / 2) @ T((0, 0.3, 0.08)), color=(1.2, 0.25, 0.2), glow=0.3)
        m.draw(hub, xform=Rx(math.pi / 2) @ T((0, 0.08, 0)), color=(0.2, 0.2, 0.22), metal=0.8)
        G.flush(img, m, s3)
        if u > 21.0:
            s3.glow(add, (-0.55, -0.45, 0.1), 0.5 * (0.6 + 0.4 * math.sin(u * 8)), (0.6, 0.08, 0.05))
        phu_de_in(img, phu_de("ngày 6/12: [áp suất tụt]", 84), 540, 430, u, 19.0)
    G.phu_de_khung(img, u, PD5)
    return impact_shake(u, 21.2, 5.0)
