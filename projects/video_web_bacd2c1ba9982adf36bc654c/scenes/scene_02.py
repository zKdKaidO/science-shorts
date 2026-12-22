from ..chung import *


def khung2(img, add, u, D):
    bien_, nhung, so = at(2, "cả một"), at(2, "Nhưng chỉ"), at(2, "những con số")
    C, R = (540, 2380), 1560
    with vector_layer(img) as d:
        sao(d, u)
        moc(d, 230, 700, 74)
        glow(d, "9FDCFF", 540, 900, 640, .22)
        k = ease(u, bien_-.4, bien_+.8)
        t = [0, nhung, nhung+1.6, so, so+1.2, so+2.4, D]
        v = [150, 150, 330, 330, 90, 440, 440]
        h = np.interp(u, t, v)
        h = h+12*sin(u*1.7)*ease(u, nhung, nhung+.5)*(1-ease(u, D-1.5, D-.5))
        def vong(c, r, a=1.):
            d.shape(c, *arc(*C, r, -pi/2-.62, -pi/2+.62, n=60), (1200, 2000), (-120, 2000), a=a)
        vong("F6FDFF/BFE6F8/6FB4DA", R)
        vong(blend("22435F", "2FA3C4", k)+"/"+blend("16304A", "0F5E8C", k)+"/0A2A4A", R-h)
        d.line("FFFFFF", 9, *arc(*C, R, -pi/2-.42, -pi/2+.42, n=60))
        for i in range(12):
            q = -pi/2-.34+i*.062
            a, b = R-6, R-h+10
            d.line("FFFFFF", 4, *[(C[0]+mix(a, b, j/6)*cos(q+.004*sin(j*2+i)), C[1]+mix(a, b, j/6)*sin(q+.004*sin(j*2+i))) for j in range(7)], a=.4)
        for i in range(40):
            q = -pi/2-.33+rnd(i)*.66+.02*sin(u*.6+i)
            r = R-h-40-rnd(i, 1)*380
            d.line("9FF0FF", 4, (C[0]+r*cos(q), C[1]+r*sin(q)), (C[0]+r*cos(q+.02), C[1]+r*sin(q+.02)), a=.45*k)
        e = ease(u, so, so+.4)
        d.line(AM, 9, *arc(*C, R-h, -pi/2-.62, -pi/2+.62, n=60), a=ease(u, nhung-.2, nhung+.4))
        for r, tt in ((330, so), (90, so+1.3), (440, so+2.5)):
            m = ease(u, tt, tt+.4)
            dashp(d, "FFFFFF", 6, arc(*C, R-r, -pi/2-.36, -pi/2+.36, n=70), a=.8*m)
        x = 540
        for s in (-1, 1):
            pass
        arr(d, AM, 13, (x, C[1]-R+h/2), (x, C[1]-R+h-6), a=e)
        arr(d, AM, 13, (x, C[1]-R+h/2), (x, C[1]-R+10), a=e)
