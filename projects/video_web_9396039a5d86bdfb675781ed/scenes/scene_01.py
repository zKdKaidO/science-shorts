from ..chung import *


from core.khong_gian import Cam3
from geometry.hinh_hoc import lathe


@lru_cache(1)
def but():
    return lathe(((0., 0.), (.012, .02), (.075, .26), (.075, 2.2), (0., 2.2)), 6)


def khung1(img, add, u, D):
    do, sau, chi = at(1, "Từ đáy rãnh"), at(1, "cao khoảng"), at(1, "Bạn đặt")
    f = ease(u, do-.9, do+.9)
    cam = Cam3((0, .02, .9), mix(-.55, -.02, f)+.02*sin(u*.4), mix(.62, .115, f), mix(5.6, 2.55, f), 34, sx=0, sy=mix(230, 190, f))
    nen3(img, "8A4A30", "D08A58", "5A2A1C", u*.2)
    m = Mesh3D(cam)
    with lighting(m, "nang_trua"):
        m.draw(tang(), color=(.36, .17, .10))
        k = ease(u, chi, chi+.6)
        if k > 0:
            m.draw(but(), m4(-.06, mix(.7, .115, k), 1.75, .36, rz=-pi/2+.10), color=(.93, .68, .16))
    m.flush(img)
    with vector_layer(img) as d:
        mat_truoc(d, cam)
    a = ease(u, do, do+.4)
    if a > 0:
        # đỉnh và rãnh gần giữa hàng gợn phía trước
        z = 2.08
        def cao(x):
            w = x+.10*sin(z*1.7)+.05*sin(z*4+x)
            return .060*(1-abs(sin(pi*w/.46)))*(1+.18*sin(z*2.3+x))+.02*sin(x*.7+z*.8)
        xs = [i*.004-.5 for i in range(180)]
        xd = max(xs, key=cao)
        xr = min([x for x in xs if abs(x-xd) < .26], key=cao)
        px, py, _ = cam.p((xd, cao(xd), z))
        qx, qy, _ = cam.p((xr, cao(xr), z))
        with vector_layer(img) as d:
            X = 250
            g = ease(u, do+.1, sau)
            dash(d, "FFFFFF", 5, (px, py), (X-40, py), a=a)
            dash(d, "FFFFFF", 5, (qx, qy), (X-40, qy), a=a)
            y = mix(qy, py, g)
            d.line(NUOC, 12, (X-20, qy), (X-20, y))
            for yy in (qy, y):
                d.line(NUOC, 10, (X-52, yy), (X+12, yy))
            # thước cạnh vạch đo
            rrect(d, "0D1B20", 84, qy-330, 92, 380, 10, a=.5*a)
            rrect(d, "FFF0C4/E8C670", 78, qy-336, 92, 380, 10, a=a)
            p = (qy-py)/6
            for i in range(-3, 28):
                yy = qy-i*p
                if yy > qy-326:
                    d.line("4A3518", 4, (170, yy), (170-(44 if i % 5 == 0 else 26), yy), a=a)
        lab(img, "≈ 6 mm", 372, (py+qy)/2-4, 56, "FFFFFF", ease(u, sau, sau+.4), black=True)
