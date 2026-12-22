from ..chung import *


def salto(d, x, y, gap=0., r=0., s=1.):
    """Rô bốt một chân. (x, y) là bàn chân, gap 0..1 là độ gập."""
    h = mix(300, 170, gap)
    w = mix(56, 128, gap)
    with d.group(x, y, r, s):
        for sg in (-1, 1):
            for c, ww in (("0E1A22", 22), ("8FD3E0", 12)):
                d.line(c, ww, (0, -20), (sg*w, -h*.45), (sg*20, -h))
            d.oval("0E1A22", sg*w, -h*.45, 16)
            d.oval("FFC56B", sg*w, -h*.45, 9)
        d.shape("26363D", (-34, -26), (34, -26), (20, 2), (-20, 2))
        d.line("FF8A5C", 12, (-30, -4), (-40, 26))
        d.line("FF8A5C", 12, (30, -4), (40, 26))
        with d.group(0, -h, -r*.6):
            rrect(d, "10202A", -76, -112, 152, 122, 24)
            rrect(d, "F4F1E6/C9D2D2/7F9398", -68, -104, 136, 106, 20)
            d.oval("10202A", 0, -52, 36)
            ring(d, "FFC56B", 6, 0, -52, 27)
            for i in range(3):
                q = i*tau/3+r*9+h*.05
                d.line("FFC56B", 6, (0, -52), (24*cos(q), -52+24*sin(q)))
            d.oval("7FE3D0", 48, -84, 7)
            d.line("10202A", 8, (-60, -108), (-150, -150))
            d.line("10202A", 8, (60, -108), (150, -150))
            d.line("7FE3D0", 9, (-184, -150), (-116, -150))
            d.line("7FE3D0", 9, (116, -150), (184, -150))


def khung7(img, add, u, D):
    phang, thanh, thu, ham, cuoi = at(7, "đáp được"), at(7, "đặt một thanh"), at(7, "Họ thử"), at(7, "hãm lúc"), at(7, "đã thực hiện")
    ten = at(7, "Salto")
    with vector_layer(img) as d:
        d.rect("24404C/173039/08131A", 0, 0, 1080, 1920)
        glow(d, "7FE3D0", 260, 900, 700, .20)
        glow(d, "FFC56B", 900, 1500, 600, .16)
        for i in range(13):
            d.line("8FD3E0", 2, (i*90, 640), (i*90, 1500), a=.07)
        for i in range(10):
            d.line("8FD3E0", 2, (0, 640+i*95), (1080, 640+i*95), a=.07)
        g = ease(u, thanh-.3, thanh+.7)
        Y = 1440
        # nền phẳng co lại thành thanh hẹp
        for X, ph in ((300, 0), (790, 1)):
            w = mix(300, 34, g)
            if ph:
                w = 34*ease(u, thanh, thanh+.8)
            if w > 2:
                d.rect("3E5661/1B2B33", X-w, Y+24, 2*w, mix(40, 300, g))
                rrect(d, "FFE0A0/D99A4C/8A5A28", X-w, Y+22, 2*w, 34, 16)
        # chuyển động
        def nhay(u, t0, t1, p, q, cao):
            t = (u-t0)/(t1-t0)
            return mix(p, q, t), Y-4*cao*t*(1-t), t
        x, y, gap, r = 300, Y, .15+.08*sin(u*3), 0
        b = [(ten-.1, ten+.75, 300, 300, 230), (phang-.75, phang+.1, 300, 300, 260), (ham-.8, ham+.05, 300, 300, 190), (cuoi, cuoi+1.35, 300, 790, 330)]
        for t0, t1, p, q, c in b:
            if u >= t1:
                x = q
                v = u-t1
                gap = .15+.75*exp(-3.2*v)*ease(v, 0, .12)
                r = (.16*exp(-1.6*v)*sin(6*v) if t0 > thanh else 0)
            if t0-.35 < u < t0:
                gap = mix(gap, .85, ease(u, t0-.35, t0-.05))
            if t0 <= u < t1:
                x, y, t = nhay(u, t0, t1, p, q, c)
                gap = .85*(1-ease(t, 0, .12))+.1*ease(t, .5, 1)
                r = .10*sin(pi*t)*(1 if q > p else 0)
        shade(d, x, Y+30, mix(120, 50, g), 12, .5)
        if u > cuoi:
            P = [(300+490*i/40, Y-170-4*330*(i/40)*(1-i/40)) for i in range(41)]
            dashp(d, NANG, 6, P, a=.6, f=ease(u, cuoi, cuoi+1.35))
        salto(d, x, y, gap, r, 1.12)
        e = win(u, ham-.1, cuoi, .3)
        for sg in (-1, 1):
            arr(d, LUC, 14, (x+sg*220, y-150), (x+sg*220, y-320), f=ease(u, ham-.1, ham+.5), a=e)
