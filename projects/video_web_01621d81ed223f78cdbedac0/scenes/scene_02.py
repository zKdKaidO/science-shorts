from ..chung import *


def khung2(img, add, u, D):
    cham, xa, dan, nga = at(2, "đã chạm"), at(2, "Hai chân sau"), at(2, "dán chặt"), at(2, "con sóc")
    B = (650, 900)
    with vector_layer(img) as d:
        rung(d, u*.3, 60)
        shade(d, 420, 1190, 420, 60, .35)
        z = 1.08+.08*ease(u, 0, D)
        with d.group(540, 800, 0, z, anchor=(540, 800)):
            canh(d, B[0], B[1]+58, 58, 520, -120)
            th = .52
            X, Y = 470, 700
            f = ease(u, nga, nga+1.5)
            # bóng mờ lật qua bên kia
            if f > 0:
                for i in range(2):
                    g = f*(.5+.5*i)
                    q = th+2.0*g
                    sx, sy = B[0]+230*cos(pi+q-.55), B[1]-6+230*sin(pi+q-.55)
                    soc(d, sx, sy, q, (B[0], B[1]), None, 1.12, duoi=.8, a=.26+.12*i, toi=.1)
            soc(d, X, Y, th, (B[0]-6, B[1]+2), None, 1.12, duoi=.7)
            # khoảng cách chân sau
            h = win(u, xa+.2, dan, .3)
            hx_, hy_ = X-255*cos(th)*1.12-100*sin(th), Y-255*sin(th)*1.12+100*cos(th)
            dash(d, "FFFFFF", 6, (hx_+20, hy_+24), (B[0]-70, B[1]+52), a=.85*h)
            d.oval("FFFFFF", hx_+20, hy_+24, 10, a=h)
            # điểm chạm
            c = ease(u, cham, cham+.3)
            r = 46+16*(1-out_cubic(min(1, max(0, (u-cham)/.6))))
            ring(d, NANG, 8, B[0]+4, B[1]+2, r, a=c)
            k = ease(u, dan, dan+.25)
            if k > 0:
                for s in (-1, 1):
                    with d.group(B[0]+4+s*mix(120, 50, k), B[1]+2):
                        d.shape(NANG, (0, -34), (-s*26, -34), (-s*26, -20), (-s*10, -20), (-s*10, 20), (-s*26, 20), (-s*26, 34), (0, 34), a=k)
            # vai còn đi tới
            m = win(u, xa+1.6, D+1, .4)
            arr(d, LUC, 15, (X+60, Y-120), (X+300, Y-20), f=ease(u, xa+1.6, xa+2.3), a=m)
