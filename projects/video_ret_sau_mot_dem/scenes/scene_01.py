from .helpers_a import (
    CX,
    G,
    LOW,
    T,
    TH1,
    TOP,
    add_glow,
    cam_path,
    chip,
    circle,
    count,
    in_out_cubic,
    in_out_sine,
    lk,
    note,
    out_back,
    out_cubic,
    pop_in,
    ribbon,
    seg,
    wipe,
    zigzag,
)


def khung1(img, add, u, D):
    cam = cam_path(u, [(0.0, lk((-0.25, 1.45, 5.9), (-1.2, 1.0, 1.75), 34)),
                       (3.4, lk((-0.15, 1.55, 5.7), (-1.15, 0.95, 1.7), 34)),
                       (5.2, lk((0.0, 7.4, 7.4), (0.0, 0.0, 0.1), 38)),
                       (D, lk((0.35, 7.0, 7.2), (0.05, 0.0, 0.0), 38))])
    m, s3 = G.scene(cam, 6, 40)
    G.draw_map(m)
    # nhiệt kế: 22 → 34 °C, rồi tụt khi khí lạnh tràn về
    tc = 22 + 12 * out_cubic(seg(u, 0.6, 3.0)) - 16 * in_out_cubic(seg(u, 8.6, 10.8))
    kc = seg(u, 8.6, 10.8)
    G.draw_thermo(m, T(TH1), G.thermo_level(tc), G.mix(G.C_HOT, G.C_COLD, kc))
    # khí lạnh tràn từ phía bắc
    kf = in_out_sine(seg(u, 8.0, 11.0))
    if kf > 0:
        G.draw_airmass(m, s3, (0.0, 0.9, -5.0 + 4.6 * kf), (3.0, 0.8, 2.4), G.C_COLD, u, a=min(1.0, kf * 2),
                       n=50, seed=3)
    G.flush(img, m, s3)

    # các trạm phá kỷ lục bật đỏ, rồi chuyển xanh khi khí lạnh tới
    if u > 4.8:
        for i, p in enumerate(G.stations()):
            t0 = 4.8 + 0.07 * i
            k = out_back(seg(u, t0, t0 + 0.3))
            if k <= 0:
                continue
            x, y, z = cam.p(p)
            if z <= 0:
                continue
            col = G.mix((1.0, 0.25, 0.18), (0.45, 0.75, 1.0), seg(u, 8.8 + 0.04 * i, 9.4 + 0.04 * i))
            circle(img, (x, y), 11 * k, tuple(col))
            ph = (u * 0.9 + G.hsh(i, 9)) % 1.0
            circle(img, (x, y), 14 + 26 * ph, tuple(col), width=3, a=(1 - ph) * 0.8)
            add_glow(add, x, y, 70, tuple(col * 0.25))
    if u < 4.8:
        x, y, z = cam.p((TH1[0] + 0.45, TH1[1] + 1.2, TH1[2]))
        count(img, 22, 34, min(x + 170, 880), y, u, 0.6, dur=2.4, unit="°C", t1=4.4)
    pop_in(img, note("DECEMBER", 64, w=380, h=230, angle=-0.05), 780, 760, u, 0.5, 4.4)
    wipe(img, ribbon("34 °C IN DECEMBER?", 60), CX, TOP, u, 0.3, 8.0)
    pop_in(img, chip("42 STATIONS · RECORD HEAT (DEC 6)", 40, fg=G.T_HOT), CX, LOW, u, 5.6, 8.2)
    wipe(img, zigzag("THEN…", "ONE NIGHT LATER", 60, 52), CX, TOP + 40, u, 8.4, 10.6)
    pop_in(img, ribbon("WHAT DID THE AIR DO?", 56, color=(40, 90, 170)), CX, TOP, u, 10.8)
    return None
