from ..chung import *


def khung1(img, add, u, D):
    quat, doi = at(1, "Chúng quạt"), at(1, "Bây giờ")
    e = ease(u, doi, doi+1.2)
    with vector_layer(img) as d:
        nen(d, u, .85*e)
        de(d)
        hang(d, u)
        k = ease(u, .1, .9)
        x = troi(u, quat-.8, 230, 62)
        y = mix(620, 1210, k*k)+12*sin(u*tau*.9)
        for i in range(8):
            t = u-.22*(i+1)
            if t > quat-.8:
                d.oval(CHAM, troi(t, quat-.8, 230, 62), 1210+12*sin(t*tau*.9), 15*(1-i/9), a=.45*(1-i/8))
        cham(d, x, y)
        e2 = win(u, quat+1, doi+.4, .4)
        arr(d, "FFFFFF", 16, (x+80, y), (x+190, y), a=e2)
        kim_nhiet(d, 960, 1090, 300, .30+.45*e, e)
