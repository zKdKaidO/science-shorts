from ..chung import *


def khung8(img, add, u, D):
    chai_, dung, neu, may, ca, chua = at(8, "Chai nước"), at(8, "đúng nơi"), at(8, "Nếu đã kiểm"), at(8, "chiếc máy trên"), at(8, "cả những vùng"), at(8, "chưa ghé")
    if u >= neu-.1:
        anh(img, "nam.jpg", u, neu-.4, D+1, "Ảnh: NASA PACE, 16.05.2024", focus=(.62, .5), zoom=(1.12, 1.0))
        with vector_layer(img) as d:
            mo_tren(d, 740, .74, "04182C")
            e = ease(u, ca, ca+.6)
            for i in range(4):
                t = (u*.4+i/4) % 1
                ring(d, NGOC, 10, 640, 1290, 60+460*t, (60+460*t)*1.0, a=e*(1-t)*.8)
        return
    with vector_layer(img) as d:
        troi(d, u)
        song_bien(d, u, 1400, vet=600 if u > chai_ else None)
        with d.group(430, 1412, .014*sin(u*1.3), 1.15):
            tau(d)
        k = pop(u, chai_-.1)
        if k > 0:
            with d.group(860, 1080, .04*sin(u*2), .95*k):
                chai(d, .8, "3FC8A0")
            e = ease(u, dung-.2, dung+.3)
            dash(d, "FFFFFF", 7, (860, 1260), (860, 1450), a=e)
            glow(d, NGOC, 860, 1470, 110, .7*e)
            d.oval(NGOC, 860, 1470, 26, 16, a=e)
            ring(d, "FFFFFF", 9, 860, 1470, 70+6*sin(u*6), 34, a=e)
        g = win(u, .2, chai_, .4)
        with d.group(800, 850, -.05, .62*max(.001, g)):
            vt(d)
