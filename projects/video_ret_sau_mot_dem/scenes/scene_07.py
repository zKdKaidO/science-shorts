from .helpers_b import (
    CX,
    G,
    LOW,
    S,
    T,
    TOP,
    add_glow,
    box_mesh,
    cam_path,
    chip,
    in_out_cubic,
    lk,
    math,
    planet,
    pop_in,
    ribbon,
    seg,
    wipe,
)


def khung7(img, add, u, D):
    kp = 1 - in_out_cubic(seg(u, 6.2, 7.0))          # địa cầu
    if kp > 0.01:
        R = 330 * (1 + 0.04 * u)
        planet(img, CX, 920, R, spin=0.6 + 0.04 * u, a=kp)
        ke = seg(u, 1.0, 2.2) * kp * (0.75 + 0.25 * math.sin(u * 3))
        for i in range(7):
            x = CX - 260 + 85 * i
            add_glow(add, x, 935 + 8 * math.sin(i), 150, (0.45 * ke, 0.18 * ke, 0.04 * ke))
        pop_in(img, chip("PACIFIC OCEAN", 38, fg=G.T_INK), CX, 520, u, 0.6, 6.0, a=kp)
        pop_in(img, chip("EL NIÑO: A WARMER WINTER", 42, fg=G.T_WARM), CX, 1330, u, 3.0, 6.0, a=kp)
    if u > 6.2:
        ka = in_out_cubic(seg(u, 6.2, 7.0))
        cam = cam_path(u, [(6.2, lk((0.2, 1.4, 7.0), (0.2, 1.0, -0.8), 40)),
                           (D, lk((1.4, 2.1, 5.9), (0.3, 1.0, -0.8), 40))])
        m, s3 = G.scene(cam, 6, 40)
        frost = in_out_cubic(seg(u, 10.2, 12.8))
        m.draw(box_mesh((12.0, 0.1, 8.0), 0.0), xform=T((0, -0.05, -1.0)),
               color=tuple(G.mix((0.30, 0.36, 0.28), (0.85, 0.88, 0.95), frost)), metal=0.1, alpha=ka)
        G.draw_peaks(m, frost, a=ka)
        G.draw_thermo(m, T((2.0, 0.0, 0.9)) @ S(0.8), 0.12, G.C_COLD, a=seg(u, 8.4, 9.0))
        if u > 11.0:
            ks = seg(u, 11.0, 12.0)
            for i in range(90):
                x = (G.hsh(i, 51) - 0.5) * 6
                z = -3.0 + 4.5 * G.hsh(i, 52)
                y = 4.0 - ((u * 0.35 + G.hsh(i, 53)) % 1.0) * 4.0
                x += 0.15 * math.sin(u * 1.3 + i)
                s3.sphere((x, y, z), 0.03, (1.0, 1.0, 1.0), a=0.85 * ks)
        G.flush(img, m, s3)
        pop_in(img, chip("WARM WINTER… STILL COLD SNAPS", 40, fg=G.T_INK), CX, LOW, u, 7.4, 10.4)
        pop_in(img, chip("JAN 2016: FROST & SNOW", 42, fg=G.T_COLD), CX, LOW, u, 12.0)
        wipe(img, ribbon("DON'T PUT YOUR COAT AWAY", 54, color=(40, 90, 170)), CX, TOP, u, 15.3)
    return None
