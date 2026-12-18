from ..art import *
from ..floor import view

def khung3(img,add,u,D):
    p=E(u,1.71,3.37)
    q=E(u,5.97,7.17)
    view(img,u,1.72+2.4*p+.21*u,1,False)
    with pen(img) as d:
        r=211-103*E(u,.16,1.12)+122*p
        for i in range(4):
            f=i*pi/2+u*.3
            ring(d,540,800,r,WHITE,5,.95,f,f+1.1)
        ring(d,540,800,r+22,LEAF,2,.6)
    veil(img,.79*p)
    with pen(img) as d:
        glow(d,530,790,423,360,'79ad82',.47*p)
        ring(d,530,790,280+u*2,LEAF,3,p*.48)
        if p>.01:rock(d,520,880,1.65*p,p)
    title(img,'BỤI [Ở ĐÂU?]',E(u,.17,.39)*(1-E(u,1.74,2.39)))
    title(img,'[BỤI GÌ?]',E(u,2.46,3.09))
    word(img,'?',530,585,126,GOLD,p)
    veil(img,q,'030813')
