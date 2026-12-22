from .art import *

def khung6(img,add,u,D):
    with vector_layer(img) as d:
        top=sea(d,u,322,.56)
        bed(d,1490)
        for i,c in enumerate(['27CAB1','1A8ACE','2150A4','31348F']):
            d.rect(c,0,top+i*(1490-top)/4,1080,(1490-top)/4,.37*ease(u,3+i*.57,4+i*.57))
        q=np.linspace(0,1,56)
        y=top+q*(1490-top)
        dots(d,'D4F7FC',322+565*q,y,4,.68)
        deflect=ease(u,7.31,9.24)
        x=322+565*q-293*q*q*deflect
        d.line(Y,7,*zip(x,y))
        light(d,x[-1],1490,Y,87,45,.95)
        a=(u*.56)%1
        ping(d,322+565*a-293*a*a*deflect,top+a*(1490-top),.54,True)
        if 10<u<15:
            h=(ease(u,10.03,12.89)-ease(u,13.22,14.93))*564
            d.line('E2F9FF',3,(159,737),(159,760+h))
            with d.group(159,766+h):
                d.rect('DD672B/FFB644/D54926',-36,-19,72,108,k=1)
                for j in [0,53]:d.rect('DBEDF7',-42,j,84,10)
                d.oval(C,0,32,11)
        if u>16.81:
            for j in range(1,6):
                d.line(C,3,*zip(322+(565-j*135)*q*(1-.52*q),y),a=.74*ease(u,16.5+j*.44,17+j*.44))
    if 9<u<10.35 or u>15:label(img,'Đường nét đứt  ·  nếu âm đi thẳng',520,1555)
