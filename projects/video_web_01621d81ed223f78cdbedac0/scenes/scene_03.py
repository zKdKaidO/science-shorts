from ..chung import *


def tui(d, th, a=1):
    """Túi vải treo dưới gốc tọa độ."""
    with d.group(0, 0, th):
        for s in (-1, 1):
            d.line("8A3F2A" if s < 0 else "B9583A", 20, (0, -26), (s*46, -10, s*70, 120, s*76, 215), a=a)
        d.shape("7E3A28", (-150, 204), (150, 204), (182, 560), (150, 592, -150, 592, -182, 560), a=a)
        d.shape("F08B62/D1623F/963D28", (-142, 210), (142, 210), (170, 552), (140, 580, -140, 580, -170, 552), a=a)
        d.line("FFC4A0", 5, (-128, 232), (128, 232), a=.7*a)
        d.line("7E3A28", 4, (-60, 240), (-74, 560), a=.35*a)
        d.line("7E3A28", 4, (70, 240), (90, 560), a=.35*a)
        d.oval("FFE3B8", 0, 400, 62, a=.9*a)
        lac(d, 0, 402, .95)


def khung3(img, add, u, D):
    day, giu, soc_, bam, duoi_ = at(3, "đẩy đáy"), at(3, "Cái quai"), at(3, "Khi con sóc"), at(3, "Bám trúng"), at(3, "đang đuổi")
    B = (540, 860)
    v = max(0, u-day-.15)
    w = 2.5
    th = -.95*sin(w*v)*exp(-.10*v)*ease(v, 0, .3)
    g = ease(u, soc_-.25, soc_+.25)
    with vector_layer(img) as d:
        d.rect(blend("3B2A3E", "2B4A38", g)+"/"+blend("6A4350", "16302A", g)+"/"+blend("1C1420", "081512", g), 0, 0, 1080, 1920)
        glow(d, blend("FFB08A", "E8A860", g), 540, mix(1100, 760, g), 800, .34)
        for i in range(9):
            d.rect("FFFFFF", i*130-20, 0, 3, 1920, a=.04*(1-g))
        shade(d, 540+260*sin(-th), 1600, 260, 34, .5*(1-g))
        if g < 1:
            with d.group(B[0], B[1]):
                tui(d, th, 1-g)
            f = win(u, day-.35, day+.9, .25)
            arr(d, NANG, 18, (180, 1370), (360, 1370), f=ease(u, day-.35, day+.1), a=f)
            if v > .9:
                P = arc(B[0], B[1], 620, pi/2-.75, pi/2+.75)
                dashp(d, "FFFFFF", 5, P, a=.4*(1-g))
                dash(d, "FFFFFF", 5, (540, 930), (540, 1540), a=.5*(1-g))
        canh(d, B[0], B[1]-4, 40, 560, -110)
        if g > 0:
            q = mix(.30, 1.02, ease(u, soc_+.2, duoi_+1.4))+.05*sin(u*1.7)
            sx, sy = B[0]+190*cos(pi+q-.45), B[1]-46+190*sin(pi+q-.45)
            soc(d, sx, sy+250*0, q, (B[0]-4, B[1]-48), None, .92, duoi=.75, a=g)
            m = ease(u, soc_+1.4, soc_+2)
            carr(d, LUC, 14, B[0], B[1]-40, 430, pi+.28, pi+1.0, f=ease(u, duoi_-1.2, duoi_+.6), a=m*.95)
        r = ease(u, giu, giu+.3)
        ring(d, NANG, 8, B[0], B[1]-34, 44+10*exp(-3*max(0, u-giu)), a=r)
        b = win(u, bam, bam+2.4)
        glow(d, NANG, B[0], B[1]-34, 140, .5*b)
