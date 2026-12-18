from .helpers_a import (
    CX,
    G,
    LOW,
    TOP,
    arrow3d,
    cam_path,
    chip,
    in_out_cubic,
    lk,
    math,
    np,
    out_cubic,
    pop_in,
    ribbon,
    seg,
    wipe,
)


def khung2(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 9.6, 7.4), (0.0, 0.0, -0.6), 38)),
                       (D, lk((0.5, 8.2, 6.6), (0.0, 0.0, -0.3), 38))])
    m, s3 = G.scene(cam, 6, 40)
    G.draw_map(m)
    ki = out_cubic(seg(u, 0.3, 2.2))
    kw = in_out_cubic(seg(u, 9.6, 12.5))          # khối lạnh yếu đi, lùi về bắc
    kg = in_out_cubic(seg(u, 11.0, 14.5))         # khí ấm tràn về
    cold_c = np.array([0.0, 1.1, -4.6 + 2.6 * ki - 1.0 * kw])
    cold_s = np.array([2.9, 0.9, 1.6]) * (1 - 0.25 * kw)
    warm_c = np.array([-4.6 + 2.9 * ki + 1.6 * kg, 0.85, 3.0 - 1.4 * ki - 1.0 * kg])
    warm_s = np.array([1.9, 0.7, 1.5]) * (1 + 0.35 * kg)
    G.draw_airmass(m, s3, cold_c, cold_s, G.C_COLD * (1 + 0.25 * seg(u, 3.4, 4.0) * (1 - kw)), u, a=ki, n=55,
                   seed=1)
    G.draw_airmass(m, s3, warm_c, warm_s, G.C_WARM * (1 + 0.2 * seg(u, 6.6, 7.2)), u, a=ki, n=45, seed=7)
    # mũi tên gió lạnh từ phía bắc, co lại khi yếu đi
    ka = seg(u, 3.6, 4.4)
    if ka > 0:
        end = -1.6 - 1.3 * kw
        m.draw(arrow3d((0.0, 1.6, -4.3), (0.0, 1.6, end), 0.07, 0.35, 0.18), color=tuple(G.C_COLD), glow=0.5,
               alpha=ka)
    # vùng áp thấp phía tây: xoáy hút khí ấm
    kl = seg(u, 10.0, 10.8)
    if kl > 0:
        c = np.array([-1.75, 0.75, 0.55])
        for arm in range(3):
            pts = []
            for j in range(40):
                r = 0.08 + 0.75 * j / 39
                th = -u * 1.6 + arm * 2.094 + j * 0.16
                pts.append(c + (r * math.cos(th), 0.02 * j / 39, r * math.sin(th)))
            s3.strip(np.array(pts), (1.0, 0.45, 0.25), px=5, a=kl * 0.9)
        s3.glow(add, c, 0.5, (0.4 * kl, 0.12 * kl, 0.05 * kl))
    kr = seg(u, 11.6, 12.4)
    if kr > 0:
        for i, (p0, p1) in enumerate((((-1.4, 1.2, 1.4), (0.5, 1.2, -0.4)), ((-1.0, 1.0, 2.0), (1.0, 1.0, 0.4)))):
            q = out_cubic(seg(u, 11.6 + 0.3 * i, 12.6 + 0.3 * i))
            p1 = np.asarray(p0) + (np.asarray(p1) - np.asarray(p0)) * max(q, 0.05)
            m.draw(arrow3d(p0, p1, 0.06, 0.3, 0.16), color=tuple(G.C_WARM), glow=0.5, alpha=kr)
    G.flush(img, m, s3)
    wipe(img, ribbon("TUG OF WAR", 60), CX, TOP, u, 0.4, 14.6)
    G.chip_at(img, cam, cold_c + (0, 0.6, 0), "COLD, DRY AIR · SIBERIA", u, 3.6, 9.4, dy=-60, fg=G.T_COLD,
              ymin=470)
    G.chip_at(img, cam, warm_c + (0, 0.5, 0), "WARM AIR", u, 6.6, 10.2, dy=-60, fg=G.T_WARM)
    G.chip_at(img, cam, (-1.75, 0.8, 0.55), "LOW PRESSURE", u, 10.3, dy=110, fg=G.T_HOT, size=38)
    pop_in(img, chip("THIS TIME: THE COLD AIR IS WEAK", 38, fg=G.T_INK), CX, LOW, u, 9.6)
    return None
