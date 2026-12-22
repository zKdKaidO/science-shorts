from ..chung import *


def khung1(img, add, u, D):
    trai, phai, truoc, la = at(1, "Bên trái"), at(1, "bên phải"), at(1, "Nhưng ngay"), at(1, "lại là")
    if u < trai-.1:
        anh(img, "x5.jpg", u, -1, trai+1, "Ảnh: NASA/Garry Tice", focus=(.52, .5), zoom=(1., 1.07))
        with vector_layer(img) as d:
            mo_tren(d, 700, .74, "0A1424")
        return
    with vector_layer(img) as d:
        s = mix(1.08, 1, ease(u, trai-.1, trai+1))+.05*ease(u, la-.2, D)
        with d.group(540, 930, 0, s, anchor=(540, 930)):
            buong(d, u, win(u, trai, truoc, .3), win(u, phai, truoc, .3), ease(u, la-.1, la+.5))
            e = win(u, truoc, la+.1, .3)
            if e > 0:
                for q in range(12):
                    d.line("FFFFFF", 7, (240+q*50, 1130), (268+q*50, 1130), a=.3*e)
            ring(d, XANH, 10, 540, 930, 420, 320, a=win(u, la+.3, D+1, .3)*.9, f=ease(u, la+.3, la+1.1))
