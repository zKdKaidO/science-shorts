from .helpers_b import (
    CX,
    G,
    LOW,
    S,
    T,
    TOP,
    arrow3d,
    cam_path,
    chip,
    in_out_cubic,
    lk,
    math,
    np,
    pop_in,
    ribbon,
    seg,
    wipe,
)


def khung6(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 8.6, 6.8), (0.0, 0.0, -0.2), 38)),
                       (D, lk((-0.4, 8.0, 6.6), (0.0, 0.0, -0.1), 38))])
    m, s3 = G.scene(cam, 6, 40)
    G.draw_map(m)
    k = in_out_cubic(seg(u, 3.0, 8.4))
    G.draw_airmass(m, s3, (-4.6 * k, 0.9, 4.6 * k), (2.7, 0.45, 2.7), G.C_WARM, u, a=1 - 0.7 * k, n=55, seed=7)
    G.draw_airmass(m, s3, (4.6 * (1 - k), 0.9, -4.6 * (1 - k)), (2.7, 0.45, 2.7), G.C_COLD, u,
                   a=min(1.0, 0.3 + k), n=55, seed=1)
    # gió: hướng tây nam → đông bắc (khí ấm) xoay thành đông bắc → tây nam (gió mùa đông bắc)
    kw = in_out_cubic(seg(u, 6.6, 8.2))
    ang = math.radians(-45 + 180 * kw)                     # hướng thổi trong mặt phẳng x–z
    d = np.array([math.cos(ang), 0.0, -math.sin(ang)]) * 0.55
    col = tuple(G.mix(G.C_WARM, G.C_COLD, kw))
    for i in range(3):
        for j in range(3):
            c = np.array([-1.4 + 1.4 * i, 1.55, -1.3 + 1.3 * j])
            m.draw(arrow3d(tuple(c - d), tuple(c + d), 0.045, 0.22, 0.12), color=col, glow=0.45, alpha=0.9)
    # nhiệt kế góc tây nam: 34 → 18 °C
    tc = 34 - 16 * in_out_cubic(seg(u, 8.8, 11.0))
    G.draw_thermo(m, T((-1.95, 0.05, 1.85)) @ S(0.9), G.thermo_level(tc),
                  G.mix(G.C_HOT, G.C_COLD, seg(u, 8.8, 11.0)))
    G.flush(img, m, s3)
    wipe(img, ribbon("DEC 9 · 9 PM", 54, color=(200, 80, 30)), CX, TOP, u, 0.3, 5.6)
    wipe(img, ribbon("DEC 10 · 6 AM", 54, color=(40, 90, 170)), CX, TOP, u, 5.9)
    pop_in(img, chip("WHOLE AIR MASS REPLACED", 42, fg=G.T_INK), CX, LOW, u, 3.0, 8.4)
    G.chip_at(img, cam, (1.4, 1.6, -1.3), "NORTHEAST WIND", u, 7.0, 8.6, dy=-80, fg=G.T_COLD, size=40)
    pop_in(img, chip("HANOI · DEC 7 HIGH: 34 °C", 38, fg=G.T_HOT), CX, LOW - 110, u, 8.8)
    pop_in(img, chip("DEC 10 LOW (FORECAST): 17–19 °C", 38, fg=G.T_COLD), CX, LOW, u, 9.8)
    return None
