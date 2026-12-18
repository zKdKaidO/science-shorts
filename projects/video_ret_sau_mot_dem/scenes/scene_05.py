from .helpers_b import (
    CX,
    G,
    T,
    TOP,
    WH,
    WL,
    box_mesh,
    cam_path,
    chip,
    impact_shake,
    in_out_sine,
    lk,
    np,
    out_cubic,
    pop_in,
    ribbon,
    seg,
    wipe,
)


def khung5(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 2.0, 9.6), (0.0, 1.55, 0.0), 40)),
                       (10.8, lk((0.3, 2.1, 9.4), (0.1, 1.55, 0.0), 40)),
                       (D, lk((2.6, 2.6, 8.6), (0.3, 1.45, 0.0), 40))])
    m, s3 = G.scene(cam, 6, 40)
    m.draw(box_mesh((14.0, 0.2, 3.0), 0.0), xform=T((0, -0.1, 0)), color=G.C_LAND, metal=0.05)
    xf = -1.2 + 2.6 * in_out_sine(seg(u, 0.4, 9.0))           # mũi nêm
    # khí ấm phía trước (nền mờ)
    # nêm khí lạnh
    m.draw(G.wedge_mesh(WL, WH, 2.0), xform=T((xf, 0.0, 0.0)), color=tuple(G.C_COLD), glow=0.35, alpha=0.6)

    def wedge_top(x):
        q = min(1.0, max(0.0, (xf - x) / WL))
        return 0.12 + q * (WH - 0.12)

    # hạt khí ấm: chạy về phía frông rồi bị nâng dọc mặt nêm; lên cao thì ngưng tụ (trắng)
    for i in range(70):
        ph = (G.hsh(i, 31) + u * 0.16) % 1.0
        h0 = 0.15 + 0.7 * G.hsh(i, 32)
        z = (G.hsh(i, 33) - 0.5) * 1.6
        if ph < 0.5:
            x = xf + 0.2 + 2.6 * (1 - 2 * ph)
            y = h0
        else:
            q = (ph - 0.5) * 2
            x = xf - WL * 0.85 * q
            y = wedge_top(x) + h0 + 1.2 * q
        kc = seg(y, 2.0, 2.6) * seg(u, 5.0, 6.0)
        col = G.mix(G.C_WARM, (1.0, 1.0, 1.0), kc)
        s3.sphere((x, y, z), 0.045, tuple(np.minimum(col, 1.0)), a=0.85)
    # mây và mưa phía trên frông
    kcl = out_cubic(seg(u, 8.4, 10.2))
    G.draw_cloud(m, (xf - 0.9, 2.75, -0.3), 1.1 * kcl, seed=3)
    G.draw_cloud(m, (xf - 2.0, 3.05, -0.6), 0.9 * kcl, seed=6)
    G.flush(img, m, s3)
    kr = seg(u, 9.6, 10.4)
    if kr > 0:
        s3r = G.scene(cam, 6, 40)[1]
        for i in range(36):
            x = xf - 0.3 - 2.2 * G.hsh(i, 41)
            z = (G.hsh(i, 42) - 0.5) * 1.2
            y = 2.45 - ((u * 2.2 + G.hsh(i, 43)) % 1.0) * 2.3
            if y > wedge_top(x):
                s3r.line((x, y, z), (x - 0.05, y - 0.2, z), (0.65, 0.8, 1.0), px=2, a=0.8 * kr)
        s3r.flush(img)
    kf = seg(u, 11.6, 12.2)
    if kf > 0:
        s3f = G.scene(cam, 6, 40)[1]
        s3f.line((xf, 0.12, 1.0), (xf - WL, WH, 1.0), (0.7, 0.95, 1.2), px=6, a=kf)
        s3f.glow(add, (xf, 0.15, 1.0), 0.4, (0.15 * kf, 0.3 * kf, 0.45 * kf))
        s3f.flush(img)
    pop_in(img, chip("COLD AIR RETURNS", 42, fg=G.T_COLD), CX, TOP, u, 0.5, 3.2)
    G.chip_at(img, cam, (xf - 2.6, 0.6, 1.0), "COLD AIR = DENSER", u, 3.4, 11.4, dy=60, fg=G.T_COLD, size=40)
    G.chip_at(img, cam, (xf - 1.0, 2.0, 0.0), "WARM AIR FORCED UP", u, 6.4, 11.4, dx=60, dy=-40, fg=G.T_WARM,
              size=40, ymin=330)
    wipe(img, ribbon("COLD FRONT", 64, color=(40, 90, 170)), CX, TOP, u, 12.0)
    return impact_shake(u, 12.0, 4.0)
