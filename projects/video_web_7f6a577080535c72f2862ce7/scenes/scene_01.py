from ..chung import *


def khung1(img, add, u, D):
    cam, gi, vien_ = at(1, "cầm lên"), at(1, "một tờ"), at(1, "đường viền")
    with vector_layer(img) as d:
        phong(d, u)
        z = mix(1.10, 1, ease(u, 0, 1.8))
        with d.group(540, 1200, 0, z, anchor=(540, 1200)):
            f = ease(u, gi-.3, gi+.7)
            if f > 0:
                with d.group(mix(900, 0, f), 0, mix(.12, 0, f)):
                    giay(d, 130, 700, 820, 800)
            coc(d, 540, 760, 640, 780, u)
            nh = win(u, cam, gi, .5)
            tam(d, 540, 1190-70*nh, 330, 360, u, 1, ease(u, vien_, vien_+.5))
            e = win(u, vien_, vien_+1.4, .2)
            if e > 0:
                q = (u-vien_)*4.5
                d.oval("FFF6D0", 540+178*cos(q), 1190+192*sin(q), 17, a=e)
