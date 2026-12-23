from ..chung import *


def khung3(img, add, u, D):
    loi, giua, minh, hat_, do, dan = at(3, "vùng kim loại"), at(3, "Vậy giữa"), at(3, "Mình phóng"), at(3, "rất nhiều hạt"), at(3, "do các muối"), at(3, "Nước biển dẫn")
    if u < loi-.1:
        anh(img, "lb.jpg", u, -1, loi+1, "Ảnh: Thomas Quine, CC BY 2.0", focus=(.55, .62), zoom=(1., 1.10))
        with vector_layer(img) as d:
            mo_tren(d, 700, .66, "14143A")
        return
    g = ease(u, giua-.3, giua+.5)
    z = ease(u, minh-.1, minh+1.0)
    with vector_layer(img) as d:
        nen(d, u, sao=g < 1)
        if g < 1:
            with d.group(-1150*g, 0):
                s = mix(.9, 1.08, ease(u, loi-.1, giua))
                with d.group(540, 1230, 0, s, anchor=(540, 1230)):
                    dat(d, 540, 1230, 360, cat=True)
                    for i in range(3):
                        t = (u*.5+i/3) % 1
                        d.line("FFFFFF", 9, *arc(540, 1230, 90+100*t, -.9, .5), a=(1-t)*.8)
        if g > 0:
            with d.group(1150*(1-g), 0):
                if z < 1:
                    # kim và cốc nước cạnh nhau
                    a = 1-z
                    with d.group(270, 1200, 0, .95):
                        d.oval("0A0C28", 0, 0, 176, a=a)
                        d.oval("D8A85A", 0, 0, 164, a=a)
                        d.oval("F6F0E0", 0, 0, 136, a=a)
                        with d.group(0, 0, .35+.03*sin(u*2)):
                            d.shape("FF6A5A", (0, -116), (24, 0), (-24, 0), a=a)
                            d.shape("4A5A9A", (0, 116), (24, 0), (-24, 0), a=a)
                    P = arc(540, 1190, 40, -pi, .62, n=20)+[(550, 1244), (540, 1270)]
                    d.line(TIM, 22, *P, a=a*ease(u, giua+.5, giua+.9))
                    d.oval(TIM, 540, 1310, 14, a=a*ease(u, giua+.5, giua+.9))
                s = mix(.62, 1.55, z)
                with d.group(mix(810, 540, z), mix(1210, 1240, z), 0, s):
                    d.shape("0A0C28", (-176, -226), (176, -226), (146, 232), (-146, 232))
                    d.shape("3A4A8A", (-164, -216), (164, -216), (136, 222), (-136, 222))
                    d.shape("5AC4E8/2A84C4", (-154, -140), (154, -140), (134, 214), (-134, 214))
                    d.line("E8FAFF", 9, (-154, -140), (154, -140))
                    d.line("FFFFFF", 9, (-132, -100), (-116, 150), a=.5)
                    e = ease(u, hat_-.3, hat_+.6)
                    m = ease(u, dan-.2, dan+.4)
                    if m > 0:
                        for sg in (-1, 1):
                            rrect(d, "0A0C28", sg*104-15, -280, 30, 420, 6, a=m)
                            rrect(d, "C8CCE0", sg*104-9, -274, 18, 408, 4, a=m)
                        d.line(VANG, 10, (-104, -278), (-104, -320), (104, -320), (104, -278), a=m)
                        glow(d, VANG, 0, -326, 90, .8*m)
                        d.oval("FFF6C0", 0, -326, 26, a=m)
                    if e > 0:
                        for i in range(14):
                            sg = 1 if i % 2 else -1
                            x = -100+200*rnd(i)+14*sin(u*1.6+i*2)
                            if m > 0:
                                x = mix(x, -84+(rnd(i)*168+sg*(u-dan)*60) % 168, m)
                            y = -100+290*rnd(i, 1)+12*cos(u*1.3+i)
                            hat(d, x, y, sg, 17, e)
