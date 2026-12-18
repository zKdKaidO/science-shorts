from .helpers_a import (
    CX,
    G,
    KM,
    T,
    TOP,
    arrow3d,
    box_mesh,
    cam_path,
    formula_card,
    in_out_sine,
    lk,
    math,
    np,
    pop_in,
    ribbon,
    seg,
    wipe,
)


def khung3(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.55, 2.2, 7.4), (0.35, 2.05, 0.0), 40)),
                       (9.5, lk((0.75, 1.9, 7.2), (0.35, 1.85, 0.0), 40)),
                       (D, lk((0.9, 2.0, 7.8), (0.4, 1.85, 0.0), 40))])
    m, s3 = G.scene(cam, 5, 30)
    m.draw(box_mesh((9.0, 0.2, 3.0), 0.0), xform=T((0, -0.1, 0)), color=G.C_LAND, metal=0.05)
    # trục độ cao
    for km in range(4):
        y = km * KM
        s3.line((-1.25, y, 0), (-0.95, y, 0), (0.75, 0.8, 0.9), px=3)
    s3.line((-1.1, 0, 0), (-1.1, 3.3, 0), (0.6, 0.65, 0.75), px=2)
    # bó khí chìm từ 3 km xuống ~0,7 km
    kd = in_out_sine(seg(u, 0.8, 10.0))
    alt = 3.0 - 2.35 * kd                       # km
    p = np.array([0.35, alt * KM, 0.0])
    r = 0.5 - 0.13 * kd
    col = G.mix(G.C_COLD * 0.9 + 0.1, G.C_HOT, kd)
    G.draw_airmass(m, s3, p, (r, r * 1.05, r), col, u, n=34, speed=1 + 4 * kd, seed=4, glow=0.45)
    # mũi tên áp suất ép vào bốn phía, dài dần khi xuống thấp
    kp = seg(u, 3.4, 4.2)
    if kp > 0:
        L = 0.18 + 0.4 * kd
        for j in range(6):
            th = j * math.pi / 3 + 0.3
            d = np.array([math.cos(th), math.sin(th), 0.0])
            a0 = p + d * (r + 0.1 + L)
            a1 = p + d * (r + 0.06)
            m.draw(arrow3d(tuple(a0), tuple(a1), 0.03, 0.12, 0.07), color=(0.9, 0.92, 1.0), glow=0.3,
                   alpha=kp * 0.9)
    # mây tan dần
    kcl = seg(u, 10.4, 13.0)
    G.draw_cloud(m, (1.65, 2.95, -0.6), 0.9 - 0.5 * kcl, seed=2, a=1 - kcl)
    G.draw_cloud(m, (2.35, 3.35, -1.4), 0.75 - 0.45 * kcl, seed=5, a=1 - kcl)
    G.flush(img, m, s3)
    for km in range(4):
        G.chip_at(img, cam, (-1.3, km * KM, 0), "%d km" % km, u, 0.4 + 0.1 * km, dx=-40, dy=0, size=32,
                  ymin=300, ymax=1700)
    if u > 1.0:
        dT = int(round(10 * (3.0 - alt)))
        G.chip_at(img, cam, p - (r + 0.1, 0, 0), "+%d °C" % dT, u, 1.0, dx=-110, dy=0, fg=G.T_HOT if dT else G.T_INK,
                  size=40, ymin=300, ymax=1500)
    wipe(img, ribbon("SINKING AIR WARMS UP", 56), CX, TOP, u, 0.3, 7.2)
    G.chip_at(img, cam, p + (0, -r, 0), "SQUEEZED", u, 4.0, 9.6, dy=70, fg=G.T_INK, size=38, ymax=1500)
    pop_in(img, formula_card("ΔT ≈ 9.8 °C / km", 56, "dry air, sinking"), CX, TOP + 30, u, 7.6)
    G.chip_at(img, cam, (1.65, 2.95, -0.6), "CLOUDS EVAPORATE", u, 10.8, dy=-140, fg=G.T_COLD, size=38)
    return None
