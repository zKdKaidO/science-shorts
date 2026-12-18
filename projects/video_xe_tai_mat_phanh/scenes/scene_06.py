from .helpers_b import (
    G,
    N_DUC,
    N_NZ,
    N_TQ,
    PD6,
    S,
    T,
    impact_shake,
    lk,
    math,
    seg,
    smooth,
    t,
    vi_tri_xe,
)


def khung6(img, add, u, D):
    t2, t3, t5, t6 = t(PD6, 2), t(PD6, 3), t(PD6, 5), t(PD6, 6)
    a0 = G.anh(img, "ramp_tq.jpg", u, -0.4, t3 + 0.3, cx=0.55, cy=0.5, z=(0.96, 1.08))
    a1 = G.anh(img, "ramp_soi_duc.jpg", u, t3, t5 + 0.3, cx=0.4, cy=0.55, z=(1.08, 0.97))
    a2 = G.anh(img, "ramp_nz.jpg", u, t5, t6 + 0.3, cx=0.5, cy=0.5, z=(0.96, 1.07))
    if max(a0, a1, a2) > 0.01:
        G.toi_duoi(img, max(a0, a1, a2))
    for a, n in [(a0, N_TQ), (a1, N_DUC), (a2, N_NZ)]:
        G.nguon(img, n, a)
    if u > t6 - 0.2:
        a = smooth(seg(u, t6 - 0.2, t6 + 0.3))
        x, v = vi_tri_xe(u, t6 - 0.3, D - 0.6)
        cam = lk((x - 6.5, 3.6, 8.0), (x + 0.6, 0.8, 0.0), 40)
        m, s3 = G.scene(cam, 20, 90)
        m.draw(G.box_mesh((34.0, 0.3, 3.6)), xform=T((15.0, 0.0, 0)), color=G.C_GRAVEL, alpha=a)
        m.draw(G.box_mesh((30.0, 0.1, 3.6)), xform=T((-15.0, -0.05, 0)), color=G.C_ROAD, alpha=a)
        m.draw(G.box_mesh((80.0, 0.08, 50.0)), xform=T((0, -0.2, 0)), color=G.C_GRASS, alpha=a)
        for z in (-1.95, 1.95):
            for k in range(18):
                m.draw(G.box_mesh((0.12, 0.6, 0.12)), xform=T((-2 + 2 * k, 0.3, z)), color=(0.9, 0.9, 0.9), alpha=a)
        lun = 0.16 * smooth(seg(x, -0.5, 1.5))
        X = T((x, -lun, 0)) @ S(0.75)
        G.ve_xe_tai(m, s3, add, X, u, a=a, hot=0.6, spin=-x * 2.4)
        for i in range(320):
            gx, gy, gz = G.soi_vi_tri(i)
            q = [gx, gy + 0.12, gz]
            for wx, _, wz in G.TRUCK_WHEELS[::2]:
                d = (x + wx * 0.75) - gx
                if 0 < d < 1.6 and abs(gz - wz * 0.75) < 0.6 and x > 0:
                    f = d / 1.6
                    q[1] += 0.9 * math.sin(math.pi * f) * min(1.0, v / 6)
                    q[2] += (0.6 if gz > wz * 0.75 else -0.6) * f * min(1.0, v / 6)
            s3.sphere(tuple(q), 0.1, G.mix(G.C_GRAVEL, (0.6, 0.55, 0.45), G.hsh(i, 84)), a=a)
        G.flush(img, m, s3)
        nl = 1 - smooth(seg(x, 0.0, 24.0))
        G.thanh_nang_luong(img, 110, 1110, 700, nl, a=a)
        G.chu_xy(img, "năng lượng", 150, 1180, u, t6, None, size=38, width=400)
        if u > t(PD6, 10) - 0.2:
            G.chu_tren(img, "dừng sau [vài trăm mét]", u, t(PD6, 10), None, y=490, size=60, width=1040)
    G.chu_tren(img, "[đường cứu nạn]", u, 0.2, t3, y=380, size=96, width=1040)
    G.chu_tren(img, "làn cụt phủ [sỏi tròn]", u, t3, t5, y=380, size=80, width=1040)
    G.chu_tren(img, "hoặc [dốc ngược]", u, t5, t6, y=380, size=84, width=1040)
    G.chu_tren(img, "sỏi [lấy đi năng lượng]", u, t6, None, y=380, size=78, width=1040)
    G.phu_de_khung(img, u, PD6)
    return impact_shake(u, t6 - 0.3 + 0.205 * (D - 0.3 - t6), 3.0)
