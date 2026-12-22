from .art import *

def khung1(img,add,u,D):
    with vector_layer(img) as d:
        move=ease(u,0,3.4)
        y=sea(d,u,317+223*move,1.04-.51*move,964-179*move,.024*sin(u*2))
        bed(d,1470+420*(1-move))
        q=min(4,max(0,u-4.45))
        end=y+(1470-y)*(1-abs(q-2)/2)
        if u>4.45:
            ray(d,(540,y),(540,end),C,5)
            if q>=2:ray(d,(540,1470),(540,end),Y,5)
            ping(d,540,end,1+.14*sin(5*u),q>=2)
        if u>=9:
            i=np.arange(38)
            dots(d,C,540,886+i*15,3)
            d.line(Y,5,(475,1465),(605,1465))
    if 4.45<=u<10.7:note(img,('%0.1f s'%q).replace('.',','),766,1060,66)
    if 12.95<u<14.57:note(img,'≈ 1 500 m/s',324,1080,57)
    if u>=14.57:note(img,'6 km ?' if u<16.15 else '6 km  hay  3 km ?',525,1150,66)
