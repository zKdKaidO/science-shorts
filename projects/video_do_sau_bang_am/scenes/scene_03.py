from .art import *

def khung3(img,add,u,D):
    with vector_layer(img) as d:
        g=ease(u,5.88,7.51)
        level=766+172*g+48*ease(u,12.47,14)*sin((u-12.5)*1.65)
        y=sea(d,u,540,.54+.42*g,level)
        bed(d,1450+380*g)
        if u<5.88:
            offset=56*(1-ease(u,1.83,2.62))
            for j in [-1,1]:
                x=540+offset*j
                ray(d,(x,y),(x,1445),C if j<0 else Y,7)
                ping(d,x,y+(1445-y)*((u*(-j)*.66)%1),.62,j>0)
        else:
            ray(d,(679,level),(911,level),C,5)
            ray(d,(540,y),(911,y),Y,5)
            ray(d,(838,level),(838,y),'FFFFFF',5)
            if u>12.55:
                i=np.arange(60)
                dots(d,Y,18*i,1250,5)
    if .2<u<5.93:
        with vector_layer(img) as d:
            d.rect('092240/06162E',128,984,824,300,1)
            d.rect('FCCE55',128,984,824,6)
        src='v' if u<.82 else r'v\,t' if u<1.86 else r'd=\frac{v\,t}{2}'
        if u>=3.54:src+=r'=3\,000\,\mathrm{m}'
        draw_formula(img,src,540,1140,size=99,color='#FFF5CA')
    if u>7.82:note(img,'Mặt biển',127,level-49,36)
    if u>10.27:note(img,'Đầu dò',537,y+58,44)
    if u>14.53:note(img,'Mốc chung',538,1317,44)
    if u>6.8:label(img,'Độ chìm được phóng đại')
