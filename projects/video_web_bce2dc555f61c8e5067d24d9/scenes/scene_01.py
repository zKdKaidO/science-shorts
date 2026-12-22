from ..chung import *


def khung1(img, add, u, D):
    ho, tram = at(1, "Một chỗ"), at(1, "Hàng trăm")
    C = (540, 1110)
    with vector_layer(img) as d:
        bien(d, u)
        z = mix(1.12, .98, ease(u, 0, D))
        with d.group(*C, 0, z, anchor=C):
            glow(d, NGOC, *C, 470, .42*ease(u, .3, 3))
            f = mix(.42, 1, ease(u, 0, ho-.3))
            dau = -.9
            vong_bot(d, *C, 340, dau, dau+f*(tau-.62), 32, 33, u)
            g = ease(u, tram-.4, tram+1.6)
            ca_con(d, *C, mix(420, 165, g), u, 110, a=.35+.65*g, s=1.15)
            k = pop(u, ho+.1)
            if k > 0:
                q = dau-.31
                x, y = C[0]+340*cos(q), C[1]+340*sin(q)
                n = 1+.05*sin(u*4)
                ring(d, CAM, 10, x, y, 92*k*n)
                for i in range(4):
                    t = i*pi/2+pi/4
                    d.line(CAM, 10, (x+104*k*cos(t), y+104*k*sin(t)), (x+132*k*cos(t), y+132*k*sin(t)))
