from ..chung import *


def khung3(img, add, u, D):
    keo, quen, con, thu, nhot, lam_, phi = at(3, "kéo lùi"), at(3, "Ở kích"), at(3, "nước có thể"), at(3, "Nhưng thu"), at(3, "tác dụng"), at(3, "Đẩy nước"), at(3, "phí mất")
    g = ease(u, thu-.1, thu+.9)
    with vector_layer(img) as d:
        nen(d, u)
        for lop, a in ((0, 1-g), (1, g)):
            if a <= 0:
                continue
            s = mix(1, .25, g) if lop == 0 else mix(2.2, 1, g)
            with d.group(540, 1160, 0, s, anchor=(540, 1160)):
                rrect(d, "0C0A20", 50, 790, 980, 740, 60, a=a)
                rrect(d, "3E78B8/2A5A94" if lop == 0 else "7A5AA0/5A4484", 66, 806, 948, 708, 48, a=a)
                if lop == 0:
                    f = ease(u, .5, keo)-ease(u, keo, quen-.2)
                    x = 300+380*f
                    t = max(0, u-quen)
                    for k, (cx, cy, r, sg) in enumerate(((760, 990, 120, 1), (740, 1330, 120, -1), (420, 1160, 90, 1))):
                        w = ease(u, .8+.2*k, 1.6+.2*k)*exp(-t*.10)
                        for j in range(3):
                            rr = r*(1-.27*j)
                            q = sg*(u*2.6*(1+.4*j))
                            d.line("CFEFFF", 11, *arc(cx+16*sin(u+k), cy, rr, q, q+4.2), a=.8*a*w)
                else:
                    f = ease(u, lam_-.2, lam_+1.0)-ease(u, lam_+1.2, phi-.1)
                    x = 330+260*f
                    for j in range(5):
                        y = 900+130*j
                        x1 = 110+230*max(0, f)*(1-abs(j-2)*.25)
                        for m in range(8):
                            xx = 120+112*m+150*f*exp(-abs(120+112*m-x)/260)*(1-abs(j-2)*.12)
                            d.oval("E0D0FF", xx, y, 11, a=.75*a)
                    dash(d, "FFFFFF", 9, (560, 830), (560, 1490), a=a)
                    xc = 560+230*f*.95
                    P = [(560, 1160), (xc, 1160)]
                    d.line(CHAM, 10, *P, a=.7*a)
                    cham(d, xc, 1160, 40, a)
                    ring(d, "FFFFFF", 11, 560, 1160, 74+6*sin(u*6), a=a*ease(u, phi-.1, phi+.3))
                rrect(d, "0C0A20", x-28, 890, 56, 540, 18, a=a)
                rrect(d, "FFF4D8", x-18, 900, 36, 520, 12, a=a)
