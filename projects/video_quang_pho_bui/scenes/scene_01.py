from ..art import *
from ..floor import view

def khung1(img,add,u,D):
    b=E(u,1.86,2.06)
    z=1+.04*u/D+.52*E(u,3.63,5.84)
    view(img,min(u,3.7),z,b)
    title(img,"[SẠCH] RỒI CHỨ?",1-E(u,1.96,2.3))
    title(img,"BỤI Ở [ĐÂU RA?]",E(u,3.76,4.13))
    with pen(img) as d:
        for i,(x,y) in enumerate([(510,800)]):
            p=E(u,3.78,4.36)
            ring(d,540+(x-510)*z,800+(y-800)*z,(84-44*p)*z,'fff699',5,p)
