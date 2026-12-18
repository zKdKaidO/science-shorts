from .helpers_b import (
    BAT_X,
    CH_X0,
    CH_X1,
    CH_Y0,
    CH_Y1,
    CX,
    G,
    HOUSE_I,
    LOW,
    Ry,
    S,
    T,
    TOP,
    add_glow,
    blit,
    box_mesh,
    cam_path,
    chip,
    chx,
    chy,
    circle,
    demand,
    hour,
    in_out_cubic,
    line,
    lk,
    math,
    np,
    panel,
    polyline,
    pop_in,
    ribbon,
    seg,
    solar,
    text_line,
    tube_along,
    wipe,
)


def khung6(img, add, u, D):
    h = hour(u)
    kn = seg(h, 17.6, 19.6)
    cam = cam_path(u, [(0.0, lk((0.9, 3.4, 9.8), (-0.05, 2.7, 0.0), 40)),
                       (15.0, lk((0.8, 3.3, 9.4), (0.0, 2.6, 0.0), 40)),
                       (D, lk((1.3, 3.1, 8.4), (0.35, 2.4, 0.0), 40))])
    m, s3 = G.scene(cam, 8, 45)
    sky = G.mix((0.30, 0.55, 0.95), (0.03, 0.04, 0.11), kn)
    m.draw(box_mesh((24.0, 14.0, 0.1), 0.0), xform=T((0, 5.0, -7.0)), color=tuple(sky), glow=0.9 - 0.75 * kn)
    m.draw(box_mesh((16.0, 0.1, 12.0), 0.0), xform=T((0, -0.05, -1.0)),
           color=tuple(G.mix(G.C_GRASS, (0.08, 0.10, 0.09), kn)), metal=0.05)
    if kn > 0.01:
        m.draw(G.stars_mesh(), color=(1.2, 1.2, 1.25), glow=1.0, alpha=kn)
    G.draw_house(m, HOUSE_I, lit=kn)                         # nhà số 2 nằm ở gốc toạ độ
    PX = G.panel_X(HOUSE_I)
    sun_k = solar(h) / 0.62
    G.draw_panel(m, PX, glint=0.6 * sun_k)
    # pin lưu trữ: sạc ban ngày, xả ban đêm
    lvl = 0.15 + 0.85 * in_out_cubic(seg(u, 2.0, 9.7)) - 0.55 * seg(u, 15.0, 19.6)
    hb = seg(u, 14.6, 15.2) * (0.6 + 0.4 * math.sin(u * 5))
    G.draw_battery(m, BAT_X, lvl, glow=hb)
    # cột điện + dây lưới
    PY = T((-1.9, 0.0, -2.4))
    m.draw(G.pylon_mesh(), xform=PY, color=(0.65, 0.67, 0.72), metal=0.6)
    grid_wire = np.array([(-1.9, 2.45, -2.4), (-1.3, 1.9, -1.2), (-0.75, 1.15, 0.0)])
    stress = seg(u, 11.0, 12.0) * (1 - seg(u, 15.0, 16.5))
    m.draw(tube_along(grid_wire, 0.018, 6), color=tuple(G.mix((0.3, 0.3, 0.32), (1.4, 0.3, 0.2), stress)),
           glow=0.8 * stress)
    m.draw(tube_along(np.array([(0.55, 0.3, 0.6), (0.9, 0.3, 0.75)]), 0.02, 6), color=(0.3, 0.3, 0.32))
    G.draw_ac(m, T((-1.05, 0.45, 0.2)) @ Ry(-math.pi / 2) @ S(0.6), u * (3 + 10 * seg(h, 11, 13)))
    G.flush(img, m, s3)
    # mặt trời theo giờ
    if h < 18.5:
        el = math.sin(math.pi * (h - 6) / 12)
        sunp = np.array([6.0 * math.cos(math.pi * (h - 6) / 12), 1.0 + 6.0 * max(el, -0.2), -6.0])
        a = 1 - seg(h, 17.5, 18.5)
        s3.glow(add, sunp, 2.2, (1.0 * a, 0.8 * a, 0.45 * a))
    roof_c = G.apply(PX, (0, 0, 0))
    house_in = np.array([0.0, 0.7, 0.4])
    bat_top = np.array([1.15, 1.05, 0.75])
    # dòng năng lượng
    def flow(p0, p1, col, a, n=7, spd=0.8, bulge=0.6):
        if a <= 0.01:
            return
        p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
        mid = (p0 + p1) / 2 + (0, bulge, 0)
        for j in range(n):
            t = (u * spd + j / n) % 1.0
            p = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * mid + t * t * p1
            s3.sphere(p, 0.045, col, a=a * (0.4 + 0.6 * math.sin(math.pi * t)))
    flow(roof_c, house_in, G.C_SUN, sun_k)
    flow(roof_c, bat_top, G.C_SUN, sun_k * seg(u, 2.0, 2.6) * (1 - seg(u, 9.4, 9.8)), bulge=0.5)
    flow(bat_top, house_in, (0.55, 1.25, 0.6), seg(u, 15.0, 15.6), bulge=0.5)
    gw_a = seg(h, 17.0, 18.0) * (1 - seg(u, 15.0, 16.0)) + 0.25 * seg(h, 12, 13) * (1 - seg(h, 16, 17))
    for j in range(7):
        t = (u * 0.9 + j / 7) % 1.0
        s3.sphere(G.along(grid_wire, t), 0.04, (1.2, 0.85, 1.2), a=gw_a)

    # ---------------- đồ thị 24 giờ (2D)
    kc = seg(u, 0.2, 0.8)
    panel(img, CH_X0 - 60, CH_Y0 - 70, CH_X1 + 60, CH_Y1 + 80, alpha=0.78 * kc, r=28)
    line(img, (chx(0), chy(0)), (chx(24), chy(0)), (0.7, 0.72, 0.8), width=2, a=kc)
    for hh, lab in ((6, "6 AM"), (12, "NOON"), (18, "6 PM"), (24, "12 AM")):
        line(img, (chx(hh), chy(0)), (chx(hh), chy(0) + 10), (0.7, 0.72, 0.8), width=2, a=kc)
        blit(img, text_line(lab, size=26, color=(200, 205, 220)), chx(hh), chy(0) + 38, a=kc)
    hs = np.linspace(0, h, max(2, int(h * 8)))
    for x in hs[::2]:
        v = solar(x)
        if v > 0.005:
            line(img, (chx(x), chy(0)), (chx(x), chy(v)), (1.0, 0.78, 0.2), width=5, a=0.55 * kc)
    polyline(img, [(chx(x), chy(solar(x))) for x in hs], (1.0, 0.85, 0.3), 4, a=kc)
    polyline(img, [(chx(x), chy(demand(x))) for x in hs], (0.95, 0.96, 1.0), 5, a=kc)
    cx, cy = chx(h), chy(demand(h))
    circle(img, (cx, cy), 10, (1.0, 1.0, 1.0), a=kc)
    add_glow(add, cx, cy, 60, (0.25, 0.25, 0.3))
    blit(img, text_line("DEMAND", size=26, color=(235, 238, 248)), CH_X0 + 40, CH_Y0 - 40, a=kc)
    blit(img, text_line("SOLAR", size=26, color=(255, 205, 70)), CH_X0 + 160, CH_Y0 - 40, a=kc)
    if u > 2.4:
        pop_in(img, chip("NOON: SOLAR PEAK", 34, fg=G.T_SUN), chx(12), chy(0.62) - 40, u, 2.6, 9.6)
    if u > 11.6:
        pop_in(img, chip("EVENING: DEMAND PEAK", 34, fg=G.T_HOT), min(chx(21), 780), chy(1.0) - 30, u, 11.8)
    pop_in(img, chip("USED AT HOME → LESS LOAD ON THE GRID", 36, fg=G.T_INK), CX, LOW, u, 5.8, 14.2)
    pop_in(img, chip("+ BATTERY = MORE SUPPORT", 44, fg=(40, 140, 70)), CX, LOW, u, 14.8)
    wipe(img, ribbon("STORE NOON SUN FOR THE NIGHT", 50), CX, TOP, u, 16.0)
    return None
