from .helpers_b import (
    E,
    PD7,
    bag,
    bubble,
    cap,
    cell,
    chips,
    cos,
    desk,
    dust,
    flash,
    ink,
    mass,
    pi,
    put,
    sin,
    snow,
    sun,
    tag,
    tau,
    vector_layer,
    wheel,
    word,
)


def khung7(img,add,u,D):
    desk(img,u)
    with vector_layer(img) as d:
        dust(d,u)
        if u<3.28:
            put(d,bag,571,757,1.16,.13*sin(u*2.3))
            for j in range(3):
                r=tau*j/3-.82+.23*sin(u*3)
                b=388-87*cos(u*5+2*j)
                cell(d,u+j,556+b*cos(r),743+b*sin(r),.75,r+pi+.1*sin(u*8))
                flash(d,556+231*cos(r),743+230*sin(r),.9*max(0,cos(u*5+2*j)),sun)
        elif u<7.36:
            h=E(u,5.54,6.56)
            with d.group(0,-640*h):
                for j in [-1,1]:
                    with d.group(540,771,s=j,sy=1):
                        d.shape('b9f3f3/5999b7',(200,-40),(459,-384),(469,-279),(303,1))
                        d.line('d5ffec',9,(219,-51),(466,-368))
                for j in range(4):
                    k=(.82*u+j*.25)%1
                    put(d,bag,560+94*cos(j*31),274+401*k,.41,.35*cos(u*6+j))
                d.rect('1493aa/084564/032238',0,954,1080,1756)
                d.line('92fbff',9,(0,953),(214,883,748,1032,1080,954))
            if u>4.06:
                chips(d,u,h)
                d.oval(ink,540,1355,892,225,.95*(1-h),3)
            with d.group(0,-640*h):
                put(d,wheel,375,732,1,3.43*u)
                put(d,wheel,705,732,1,-3.43*u+pi/12)
            for i in range(9):
                k=(u*.65+i*.13)%1
                bubble(d,115+i*106+23*sin(7*k),1257-k*(262+441*h),11+11*cos(i)**2,a=1-k)
        else:
            with d.group(540,792,s=.85+.15*E(u,7.36,7.99),anchor=(540,792)):
                put(d,mass,0,0)
                if u<9.72:
                    for j in range(10):
                        h=1-E(u,7.36+.19*j,7.84+.19*j)
                        d.rect(ink,260,519+j*56,560,54,.87*h)
                for i in range(13):
                    a=E(u,13.4+i*.056,13.59+i*.056)
                    x=286+i%10*56;y=545+i//10*56
                    d.rect('ffa667/f46043',x-23,y-23,46,46,a)
                    d.rect(snow,x-23,y-23,46,4,a)
    if u>=7.36:
        tag(img,'1 NHÀ MÁY TÁI CHẾ TẠI ANH',540,289,706)
        word(img,'Khối lượng nhựa đầu vào',540,1133,42)
        if u<11.2:word(img,'100 phần',540,419,60,sun,E(u,7.5,8.1))
        elif u<13.45:word(img,'Nếu không lọc',540,419,57,sun)
        else:word(img,'Tới 13% nếu không lọc',540,418,56,'ff9765')
    if 5.97<=u<7.36:tag(img,'VI NHỰA',540,376,285,sun,E(u,5.99,6.33))
    cap(img,u,PD7)
