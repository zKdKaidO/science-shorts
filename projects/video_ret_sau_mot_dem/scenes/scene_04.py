from .helpers_a import (
    CX,
    G,
    LOW,
    T,
    TOP,
    box_mesh,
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


def khung4(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((0.0, 1.0, 5.4), (0.0, 2.0, -2.0), 42)),
                       (5.2, lk((0.1, 1.1, 5.2), (0.0, 1.9, -2.0), 42)),
                       (7.2, lk((0.0, 2.8, 5.2), (0.0, 1.3, -1.6), 42)),
                       (D, lk((-0.3, 2.9, 5.0), (0.0, 1.3, -1.6), 42))])
    m, s3 = G.scene(cam, 6, 40)
    kn = in_out_cubic(seg(u, 5.0, 6.8))         # ngày → đêm
    sky = G.mix((0.30, 0.55, 0.95), (0.03, 0.04, 0.11), kn)
    m.draw(box_mesh((16.0, 11.0, 0.1), 0.0), xform=T((0, 4.0, -6.5)), color=tuple(sky), glow=0.9 - 0.75 * kn)
    m.draw(box_mesh((12.0, 0.05, 10.0), 0.0), xform=T((0, -0.025, -1.5)),
           color=tuple(G.mix((0.55, 0.53, 0.5), (0.12, 0.12, 0.15), kn)), metal=0.2)
    m.draw(G.city_mesh(), color=tuple(G.mix((0.80, 0.76, 0.70), (0.22, 0.22, 0.30), kn)), metal=0.15)
    if kn > 0.01:
        m.draw(G.stars_mesh(), color=(1.2, 1.2, 1.25), glow=1.0, alpha=kn * (0.75 + 0.25 * math.sin(u * 2.5)))
        m.draw(G.windows_mesh(), color=(1.3, 0.95, 0.5), glow=1.0, alpha=kn)
    # lớp khí ấm phủ trên mái nhà ban đêm
    kb = seg(u, 6.4, 7.8)
    if kb > 0:
        G.draw_airmass(m, s3, (0, 2.6, -1.8), (3.6, 0.55, 2.6), G.C_WARM, u, a=kb, n=50, seed=11, glow=0.5)
    G.flush(img, m, s3)
    sun = np.array([1.4, 4.6, -6.0])
    if kn < 1:                                  # nắng: hào quang + chùm tia (lớp cộng sáng)
        a = 1 - kn
        s3.glow(add, sun, 2.2, (1.0 * a, 0.85 * a, 0.5 * a))
        kbeam = seg(u, 1.2, 2.2) * a
        for i in range(5):
            gp = np.array([-1.6 + 0.8 * i, 0.0, -0.2 - 0.6 * G.hsh(i, 3)])
            s3.beam(add, sun, gp, 0.08, (0.35 * kbeam, 0.28 * kbeam, 0.12 * kbeam))
            s3.glow(add, gp, 0.35, (0.3 * kbeam, 0.22 * kbeam, 0.08 * kbeam))
    pop_in(img, chip("NOON", 40, fg=G.T_WARM), 880, TOP + 150, u, 0.4, 5.0)
    pop_in(img, chip("NIGHT", 40, fg=G.T_COLD), 880, TOP + 150, u, 6.2)
    wipe(img, ribbon("CLEAR SKY = MORE SUNSHINE", 54), CX, TOP, u, 1.8, 5.0)
    if u > 7.9:
        tn = int(round(34 - 10 * out_cubic(seg(u, 8.0, 10.0))))
        pop_in(img, chip("%d °C AT NIGHT" % tn, 60, fg=G.T_WARM), CX, 1250, u, 8.0)
    pop_in(img, chip("+4 TO 6 °C ABOVE NORMAL", 40, fg=G.T_HOT), CX, LOW, u, 10.9)
    return None
