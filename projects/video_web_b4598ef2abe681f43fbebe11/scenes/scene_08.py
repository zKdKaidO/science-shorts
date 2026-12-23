from ..chung import *


def khung8(img, add, u, D):
    cot, man, nhiet, muon, voi, tai, luc = at(8, "cả cột nước"), at(8, "Độ mặn"), at(8, "nhiệt độ"), at(8, "Muốn dùng"), at(8, "Nhưng với bản"), at(8, "tại sao một"), at(8, "lúc dòng nước")
    g = ease(u, voi-.3, voi+.6)
    with vector_layer(img) as d:
        nen(d, u)
        if g < 1:
            with d.group(-1150*g, 0):
                h = 860*ease(u, -.2, cot+.5)
                t = ease(u, nhiet-.1, nhiet+.7)
                d.rect("0A0C28", 292, 752, 496, h+16)
                d.rect("54BCE4/2A74B8/123A78", 300, 760, 480, h)
                if t > 0:
                    d.rect("FF8A5A/FF8A5A", 300, 760, 480, min(h, 230), a=.45*t)
                    d.rect("FF8A5A", 300, 990, 480, 90, a=.22*t)
                d.line("E8FAFF", 11, *[(300+24*i, 760+7*sin(i*.8+u*2)) for i in range(21)])
                e = ease(u, man-.1, man+.6)
                for i in range(34):
                    x, y = 330+420*rnd(i), 800+(rnd(i, 1)*780+u*10) % 780
                    d.rect("FFFFFF", x-8, y-8, 16, 16, a=e*.9)
                w = .5+.5*e*.6+.4*t
                for i in range(5):
                    y = 860+165*i
                    if y < 740+h:
                        q = (u*.7+i*.2) % 1
                        d.line(VANG, 10*w, (320, y), (760, y), a=.35+.3*w)
                        for j in range(3):
                            d.oval("FFF6C0", 320+440*((q+j/3) % 1), y, 11*w+4)
                e = ease(u, muon, muon+.5)
                if e > 0:
                    for i in range(3):
                        k = pop(u, muon+.4*i)
                        with d.group(910, 900+260*i, 0, max(.01, k)):
                            rrect(d, "0A0C28", -86, -86, 172, 172, 26)
                            rrect(d, "4A4A90", -77, -77, 154, 154, 20)
                            d.line(TIM, 9, *[(-56+112*j/12, 30-46*j/12*(.4+.3*i)+9*sin(j*1.9+i)) for j in range(13)])
        if g > 0:
            with d.group(1150*(1-g), 0):
                x = 540
                sh = (u-luc)*.8
                giay(d, 900)
                giay(d, 1240)
                for y, c, b in ((900, BIEN, 88), (1240, "8A6AE8", 70)):
                    P = [(84+912*i/120, y-b*sin((i-60)*.105+.0+sin(u-luc)*.0-max(-3, min(0, sh))*.9)) for i in range(121)]
                    d.line(c, 11, *P)
                k = ease(u, tai-.4, tai+.2)
                # tấm thẻ lật, hiện vệ tinh có cần đo
                with d.group(540, 1580, 0, 1, sy=1):
                    if k < .5:
                        w = 280*(1-2*k)
                        rrect(d, "0A0C28", -w-8, -110, 2*w+16, 220, 20)
                        rrect(d, "F4C45A/D8963A", -w, -100, 2*w, 200, 16)
                        if k < .1:
                            P = arc(0, -24, 34, -pi, .62, n=20)+[(8, 28), (0, 48)]
                            d.line("3A2A5C", 20, *P)
                            d.oval("3A2A5C", 0, 72, 13)
                    else:
                        with d.group(-60, 0, -.05, 1.1*(2*k-1)):
                            vt(d)
                e = ease(u, luc, luc+.6)
                if e > 0:
                    glow(d, VANG, x, 1070, 200, .4*e)
                    d.line(VANG, 12, (x, 770), (x, mix(770, 1370, e)))
                    for y in (900, 1240):
                        ring(d, "FFFFFF", 10, x, y, 42+5*sin(u*6), a=e)
