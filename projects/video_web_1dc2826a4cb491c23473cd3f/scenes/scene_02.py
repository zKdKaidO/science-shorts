from ..chung import *


def khung2(img, add, u, D):
    co, hen, bay = at(2, "Có đấy"), at(2, "Hôm nay"), at(2, "đang bay")
    g = ease(u, hen-.4, hen+1.2)
    with vector_layer(img) as d:
        bg(d, "050E28/0E3A66/8CD0DC", [("C8F4F0", 540, 1500, 600, .18)])
        d.rect("0E3A66/2C7CA8/8CD0DC", 0, 0, 1080, 1920, a=1-g)
        for i in range(40):
            d.oval("FFFFFF", 1080*rnd(i), 640+420*rnd(i, 1), 2+3*rnd(i, 2), a=.8*g*(.5+.5*sin(u*2+i)))
        y = mix(1430, 1560, g)
        song_bien(d, u, y, vet=540)
        s = mix(2.5, .62, g)
        with d.group(mix(-330, 540, g), y+12, .012*sin(u*1.3), s):
            tau(d)
        if g < 1:
            with d.group(560, 1190+8*sin(u*2), .05*sin(u*2.2), .9):
                d.line("F4F8FA", 8, (-660, -340), (0, -470), (0, -196), a=1-g)
                chai(d, 0, a=1-g)
            with d.group(860, 1060, .12, .95*(1-g)+.001):
                dong_ho(d, u+9*win(u, .5, hen, .5))
        if g > 0:
            X = mix(1500, 540, ease(u, hen+.3, bay+.6))
            e = ease(u, bay-.2, bay+.5)
            d.shape(NGOC, (X-14, 960), (X+14, 960), (X+230, y+30), (X-230, y+30), a=.26*e)
            f = .5+.5*sin(u*3)
            d.line("FFFFFF", 10, (X-14+20*f*.4, 966), (mix(X-225, X+225, f), y+26), a=.7*e)
            with d.group(X, 850, -.06, .95):
                vt(d)
