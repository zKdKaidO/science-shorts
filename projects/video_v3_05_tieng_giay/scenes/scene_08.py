from .studio import *
from .contact import touch,hand,footprint

def khung8(img, add, u, D):
    with vector_layer(img) as d:
        lab(d,u)
        if u<4.84:
            touch(d,u,1.84)
        elif u<16.19:
            a=ease(u,4.84,6.12)
            xx=466+62*sin(1.38*u)
            with d.group(xx,1074+193*(1-a),r=-.16,s=.79+.18*a):
                stamp(d,hand,0,0)
                for j,(x,y) in enumerate([(-180,-227),(-78,-337),(23,-371),(138,-323),(255,-48)]):
                    glow(d,x,y,62,91,"FDF5C9",(.37+.17*sin(u+j))*a)
                if u>8.97:
                    h=ease(u,8.97,10.47)
                    for j,(x,y,rx,ry) in enumerate([(-100,62,77,103),(66,151,70,101),(-19,-8,117,50)]):
                        glow(d,x,y,rx*1.47,ry*1.4,AQUA,h*.93)
                        d.oval("A8FADB/30AEBD",x,y,rx*.83,ry*.85,a=.86*h,k=2)
                        for k in range(4):
                            dx=rx*.41*sin(u*(1.7+j*.31)+k*1.65)
                            dy=ry*.48*sin(u*(2.14+.21*k)+k*3+j)
                            with d.group(x+dx,y+dy,r=sin(j*8+k)*1.66+u*.38):
                                d.oval("135172",0,0,13+5*cos(u*3+k*6),3.2,a=h*.82)
            if u>8.38:
                glow(d,487,1056,314,293,AQUA,.14)
            for sx in (96,947):
                d.line("B4F1FF",3,(sx,634),(sx,1420),a=.38)
                d.line("4DB1D2",2,(sx+8,634),(sx+8,1420),a=.4)
        else:
            # Finish on the tread, not another squeak.
            stamp(d,footprint,517,962,s=.88+.20*ease(u,16.19,D),r=-.16)
            glow(d,534,1027,316,238,"41BBA4",.41)
            d.line(MILK,20,(157,1726),(917,1450),a=.46)
