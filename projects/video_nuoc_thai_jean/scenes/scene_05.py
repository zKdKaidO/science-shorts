from .helpers_b import (
    BangVe,
    G,
    PD5,
    RECT,
    S,
    T,
    cam_path,
    chip,
    circle,
    impact_shake,
    line,
    lk,
    math,
    pop_in,
    seg,
    smooth,
    t,
)


def khung5(img, add, u, D):
    tb1, tb2, tb3 = t(PD5, 2), t(PD5, 6), t(PD5, 8)
    if G.dang(u, None, tb1):                                   # màu chàm loang trong nước
        G.nen_doc(img, (0.05, 0.12, 0.15), (0.01, 0.03, 0.05))
        cam = cam_path(u, [(0, lk((0, 0, 5.5), (0, 0, 0), 40)), (tb1, lk((0, 0.3, 4.6), (0, 0, 0), 40))])
        m, s3 = G.scene(cam, 3, 15)
        lan = smooth(seg(u, 0.2, tb1))
        for i in range(60):
            ang = i * 2.39996
            rr = (0.2 + 2.2 * lan) * (0.3 + 0.7 * G.hsh(i, 1))
            p = (rr * math.cos(ang), rr * math.sin(ang) * 0.8, -1.5 * G.hsh(i, 2))
            s3.sphere(p, 0.35 + 0.3 * G.hsh(i, 3), G.C_INDIGO, a=0.32)
        G.flush(img, m, s3)
        G.chu_tren(img, "thuốc nhuộm [vô can]?", u, t(PD5, 0), t(PD5, 1), y=400, size=74, width=1000)
        if u >= t(PD5, 1):
            pop_in(img, chip("KHÔNG", 96, fg=(176, 22, 30), angle=-6), 540, 430, u, t(PD5, 1), tb1)
    if G.dang(u, tb1, tb2):                                    # nửa trong / nửa đục
        G.nen_doc(img, (0.06, 0.18, 0.20), (0.01, 0.05, 0.06))
        cam = cam_path(u, [(tb1, lk((0, 0.8, 6.4), (0, 0.4, 0), 42)), (tb2, lk((0.8, 0.6, 5.6), (0.3, 0.4, 0), 42))])
        m, s3 = G.scene(cam, 4, 20)
        duc = smooth(seg(u, tb1, t(PD5, 4) + 0.5))
        m.draw(G.box_mesh((12, 0.5, 6)), xform=T((0, -1.6, -1)), color=(0.25, 0.22, 0.16))
        for i in range(10):
            x = -2.6 + 0.55 * i
            phai = x > 0
            G.rong(m, (x, -1.35, -0.4 * G.hsh(i, 2)), u, i, cao=1.5 + 0.8 * G.hsh(i, 1),
                   mau=G.mix(G.C_WEED, (0.08, 0.15, 0.10), duc * 0.8 if phai else 0.0))
            ra = 1.0 if not phai else 1 - duc
            for j in range(4):                                 # bọt ô-xi do quang hợp
                if G.hsh(i * 7 + j, 3) > ra:
                    continue
                ph = (u * 0.4 + G.hsh(i * 7 + j, 4)) % 1.0
                s3.sphere((x + 0.1 * math.sin(u * 2 + j), -0.4 + 3.2 * ph, -0.2), 0.045, G.C_O, a=0.9 * (1 - ph))
        G.flush(img, m, s3)
        img.put(RECT, 810, 960, 272, 964, G.C_INDIGO, 0.78 * duc)
        G.tia_nang(add, u, a=1.0, n=3, x0=270, dai=1500)
        G.tia_nang(add, u, a=1.0, n=3, x0=810, dai=1500 * (1 - 0.85 * duc))
        line(img, (540, 230), (540, 1250), (1, 1, 1), width=4, a=0.5)
        G.chu_tren(img, "đậm màu = [chắn nắng]", u, tb1, tb2, y=380, size=76, width=1000)
        G.chu_tren(img, "không quang hợp, [hết ô-xi mới]", u, t(PD5, 4), tb2, y=480, size=50, width=1000)
    if G.dang(u, tb2, tb3):                                    # mang cá
        G.nen_doc(img, (0.03, 0.05, 0.14), (0.0, 0.01, 0.04))
        cam = cam_path(u, [(tb2, lk((0.8, 0.4, 5.2), (0.3, -0.1, 0), 36)), (tb3, lk((1.4, 0.3, 4.2), (0.4, -0.1, 0), 36))])
        m, s3 = G.scene(cam, 2, 10)
        G.ca(m, (0, 0, 0), u, huong=0.0, k=1.6, boi=0.4)
        hong = smooth(seg(u, t(PD5, 7), t(PD5, 7) + 1.0))
        for s in (-1, 1):
            m.draw(G.sphere_mesh(0.12, 20), xform=T((0.38 * 1.6, 0.0, s * 0.15 * 1.6)) @ S((0.5, 1.2, 0.3)),
                   color=G.mix((0.9, 0.25, 0.3), (0.35, 0.10, 0.18), hong), glow=0.3 * (1 - hong))
        G.flush(img, m, s3)
        G.nhan(img, cam, (0.62, -0.1, 0.25), "[mang cá] tổn thương", u, t(PD5, 7) + 0.3, tb3, dy=160, size=44)
        G.chu_tren(img, "thí nghiệm trên cá", u, t(PD5, 6), tb3, y=400, size=74)
        G.chu_tren(img, "thuốc nhuộm chàm", u, t(PD5, 6) + 0.3, tb3, y=495, size=58)
    if G.dang(u, tb3, None):                                   # bể có lỗ rò + vòi bị khoá (doodle)
        G.nen_doc(img, (0.04, 0.05, 0.10), (0.01, 0.01, 0.03))
        b = BangVe(img, add, u, D, ten="be_o_xi")
        x0, x1, y0, y1 = 250, 760, 600, 1010
        muc = 0.85 - 0.6 * smooth(seg(u, tb3 + 0.8, D - 0.2))
        h = (y1 - y0) * muc
        img.put(RECT, (x0 + x1) / 2, y1 - h / 2, (x1 - x0) / 2 - 10, h / 2, G.C_O, 0.45 * smooth(seg(u, tb3, tb3 + 0.6)))
        b.ve_hinh("duong", (x0, y0 - 40), (x0, y1), t0=tb3, dur=0.35, do_day=7)
        b.ve_hinh("duong", (x0, y1), (x1, y1), t0=tb3 + 0.3, dur=0.35, do_day=7)
        b.ve_hinh("duong", (x1, y1), (x1, y0 - 40), t0=tb3 + 0.6, dur=0.35, do_day=7)
        # lỗ rò đáy trái: tinh bột rút cạn
        b.ve_hinh("mui_ten", (x0 + 60, y1 + 10), (x0 - 30, y1 + 170), mau=(255, 236, 200), t0=tb3 + 0.9, dur=0.5, do_day=6)
        for i in range(5):
            ph = (u * 0.9 + i / 5) % 1.0
            if u > tb3 + 1.0:
                circle(img, (x0 + 50 - 80 * ph, y1 + 20 + 150 * ph), 9, G.C_O, a=0.8 * (1 - ph))
        # vòi nạp phía trên phải: màu nhuộm khoá lại
        b.ve_hinh("duong", (x1 + 140, y0 - 150), (x1 - 60, y0 - 150), t0=t(PD5, 9), dur=0.4, do_day=8)
        b.ve_hinh("duong", (x1 - 60, y0 - 150), (x1 - 60, y0 - 90), t0=t(PD5, 9) + 0.35, dur=0.2, do_day=8)
        b.ve_hinh("khoanh", x1 + 40, y0 - 150, 46, 46, mau=(255, 70, 60), t0=t(PD5, 9) + 0.6, dur=0.5, do_day=6)
        if u > t(PD5, 9) + 1.0:
            G.dau_x(img, x1 + 40, y0 - 150, 26, a=smooth(seg(u, t(PD5, 9) + 1.0, t(PD5, 9) + 1.3)), w=10)
        b.xong()
        G.nhan_2d(img, "tinh bột: [rút cạn]", 330, 1225, u, tb3 + 1.0, size=48)
        G.nhan_2d(img, "màu: [khoá vòi]", 760, 445, u, t(PD5, 9) + 0.6, size=48)
        G.chu_tren(img, "bể ô-xi của kênh", u, tb3, None, y=330, size=64)
    for tb in (tb1, tb2, tb3):
        G.toi(img, u, tb)
    G.phu_de_khung(img, u, PD5, y=1440 if u >= tb3 else G.PD_Y)
    return impact_shake(u, t(PD5, 1), 5.0)
