from .scene_01 import *

@directed
def scene(p):
    k,u,t,q=p.k,p.u,p.t,p.q
    bed(p,'040616/0d1032/020712')
    with vector_layer(p.img) as d:stamp(d,sky,0,0)
    if k in (1,12) or (k==2 and u<.39):
        plate(p,'webb','ESA/Webb, NASA & CSA, G. Mahler  ·  CC BY 4.0',1150,(.5,.493),.078)
        if k==12:
            a=q*(1-sm(u,.83,.96))
            p.l(388,693,539,857,Y,4,a)
            p.tag('Thiên hà gần',277,659,31,Y,a,374,D)
            p.l(711,1000,625,1048,B,4,a)
            p.tag('Ảnh nguồn xa',803,953,31,B,a,308,D)
        return
    if k<=7:
        f=sm(u,.58,.94) if k==2 else 1
        show=0 if k==4 else sm(t,0,1.4) if k==5 else 1
        with vector_layer(p.img) as d:
            if k<=3:
                d.line('cfe0ed',4,(508-353*f,881),(508+351*f,881),a=f)
            if k==4:
                ray(d,t,0,sm(u,.12,.48),0)
                ray(d,t,269,sm(t,p.at-.46,p.at+1.99),0)
            if k==5:
                d.line('56719b',4,(158,881),(864,612))
                ray(d,t,269,1,sm(t,2,p.at+.54))
            if k in (6,7):
                for j in (-1,1):
                    ray(d,t,j*(269+82*sm(u,0,.26) if k==6 else 351),sm(u,.04,.36) if k==6 and j<0 else 1,1,1+.575*sm(u,.43,.77) if k==7 else 1)
            stamp(d,nebula,511-353*f,881,.64,r=.12*t,sy=.46,args=(B,))
            if show>0:stamp(d,nebula,511,881,.98*show,r=-.09*t,sy=.81*show,args=(Y,))
            if f>.22:stamp(d,camera,519+367*f,881,.92*f)
            if k==7:
                for a in (-1,1):
                    h=sm(u,.73,.83)
                    if h>.02:stamp(d,nebula,462,881+a*197,.46*h,args=(B,))
        if k in (2,3):
            p.tag('Nguồn xa',199,1006,32,B,f,235,D)
            p.tag('Thấu kính',516,749,34,Y,f,268,D)
            p.tag('Kính thu',832,1012,32,W,f,236,D)
        if k==4:p.tag('Tia đi hụt',741,771,34,Y,sm(u,.86,.95),361,D)
        if k==5:p.tag('Tia đã đổi hướng',526,1066,37,B,q)
        if k==7:p.tag('Nét đứt  ·  hướng nhìn',514,1158,29,Y,q)
        model(p,'Mô phỏng',184)
    elif k in (8,9,11):
        with vector_layer(p.img) as d:
            c=sm(t,p.at-1,p.at+.9) if k==11 else 0
            rad=(161+65*c) if k==11 else 212
            z=sm(u,.66,.98) if k==8 else 1
            stamp(d,nebula,517,876,.98+c*.26,r=.125*t,sy=.64+c*.21,args=(Y,))
            phi=.85*z if k==8 else .85+pi*sm(u,0,.87)
            if k==11:
                halo(d,517,876,rad,0,2*pi)
            else:
                for j in (0,pi):
                    ang=phi+j-pi*.5
                    x=517+rad*cos(ang);y=876+rad*sin(ang)
                    ext=.014+pi*sm(u,.29,.91) if k==9 else .014
                    halo(d,517,876,rad,ang-ext,ang)
                    stamp(d,nebula,x,y,.54-.32*sm(u,.18,.72)*(k==9),r=t*.24,sy=.36,args=(B,))
                    if k==8:d.line(B,4,(517,876),(x,y),a=.75)
        if k==11:
            arrow(p,517,876,517+rad,876,Y)
            p.tag('Cùng khoảng cách',519,1158,31)
            p.tag('Bán kính',636,810,32,Y)
        model(p,'Góc nhìn từ kính  ·  mô phỏng',406)
    else:
        with vector_layer(p.img) as d:
            for j in (0,1):
                x=280+473*j
                stamp(d,nebula,x+25*j*q,890,.52,args=(B,))
                stamp(d,nebula,x,890,.81,r=t*.088,args=(Y,))
                for h in (0,pi):
                    gap=(1.07 if h else .72)*j*sm(t,p.at-.3,p.at+2)
                    halo(d,x,890,172,h+gap-pi*.5,h+pi*.5-gap)
        p.tag('Thẳng hàng',280,1118,37,W)
        p.tag('Lệch trục',753,1118,37,Y,q)
        model(p,'Mô phỏng cùng tỉ lệ',287)
