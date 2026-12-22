from .scene_01 import *

def chart(p):
    u=p.u;t=p.t;k=p.k
    if k==10 and t<6.64:
        field(p)
        for j,(at,c) in enumerate(((0,O),(1.4,B),(3.28,Y))):
            if t>=at:touch(p,j,sm(t,at,at+1.42))
        return
    root=539+111*sm(u,.72,.98) if k==10 else 482
    def h(x):return 730+310*exp(-((x-root)/195)**2)
    v=sm(t,6.6,8.85) if k==10 else 1
    p.arrow(164,1075,164,708,W,5);p.arrow(164,1075,941,1075,W,5)
    p.tag('Hiệu suất',235,666,32);p.tag('Cỡ hạt',834,1120,33)
    with vector_layer(p.img) as d:
        for j in range(4):d.line('c4edfb',2,(161,744+86*j),(930,744+86*j),a=.23)
        if v>.02:
            xs=np.arange(174,174+738*v,7)
            d.line(B,9,*[(x,h(x)) for x in xs])
    if v>.62:
        p.dot(root,h(root),14,Y)
        p.tag('Khó giữ nhất',root,955,34,Y,p.q)
    if k==11:
        p.tag('0,3 µm',518,718,60,Y,p.q)
        p.tag('Cỡ hạt thử  ·  EPA',518,792,31,W,p.q)
    model(p,'Đồ thị định tính',450,598)
@directed
def scene(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    bed(p,'0b0e1d/1d455b/050e1c',('1b97b2',430,836,572,551,.28,3))
    if k==1 or (k==12 and .3<u<.57):
        if k==12 or u<.59:rice(p,sm(u,0,.51) if k==1 else sm(u,.31,.54))
        else:
            with vector_layer(p.img) as d:stamp(d,accordion,0,0)
            x=175+638*sm(u,.6,.99);p.ball(x,923,20,Y)
        model(p)
    elif k==2 and u<.214:
        plate(p,'hepa','HEPA  ·  MassDEP  /  CC BY 2.0',1609,(.58,.5),.16)
    elif (k==2 and t<p.at) or (k==12 and u<=.3):
        with vector_layer(p.img) as d:stamp(d,accordion,13*sin(t) if k==2 else 0,0)
        if k==12:
            p.rect(763,678,101,92,'205268')
            p.flow([(294,620),(681,620),(761,633),(761,1080),(888,1100)],Y,10,9,.32,q)
            p.tag('Luồng đi tắt',423,763,36,Y,q,534,D)
        model(p)
    elif k in (2,3):
        with vector_layer(p.img) as d:
            stamp(d,fluff,-105*u,0,1+.16*u,a=.42)
            for j in range(4):
                x=362+j*233-291*sm(t,3.2,10)*(k==3)
                for r in (-1,1):
                    y=856+139*r+31*sin(4*j)
                    with d.group(x,y,r=.28*sin(j*15+r)):
                        d.oval('0a2034',0,49,158,163,.76,3)
                        d.oval('f6f6d3/6a8f99/2d495b',0,0,101,99)
                        d.oval('fff7ca',-27,-48,44,28,.56,3)
                        for m in range(16):
                            f=7*m
                            d.oval('456a76',76*sin(f),71*cos(f),8,8,.37)
        if k==3:p.ball(151+427*sm(t,1,9),856+31*sin((151+427*sm(t,1,9)+291*sm(t,3.2,10)-362)*4/233),26,O)
        veil(p,690,1016);model(p,'Sợi phóng đại',223)
    elif k in (10,11):chart(p)
    elif k==7 and t<6.45:
        with vector_layer(p.img) as d:
            stamp(d,sedan,0,0)
            stamp(d,car,214+343*sm(t,.22,4.84),901)
        p.dot(613,785,21,Y,q,6);p.tag('Gương',674,644,39,Y,q)
        model(p,'Ví dụ nhìn từ trên',264)
    else:
        field(p)
        model(p,'Mô phỏng phóng đại',281)
        if k==4:
            for j,c in enumerate([O,B,Y]):p.ball(115,791+j*86,[46,29,13][j]*max(.001,sm(u,.7,.83)),c)
        if k in (5,6,7,12):
            if k in (5,12):touch(p,0,sm(u,.12,.62) if k==5 else sm(u,.57,.71))
            if k in (6,7,12):
                touch(p,1,.96*sm(u,.08,.66) if k==6 else sm(t,6.45,7.81) if k==7 else sm(u,.68,.82))
            if k==12:touch(p,2,sm(u,.77,.91))
        if k in (8,9):
            if k==9:touch(p,2,sm(t,0,p.at+.81))
            for j in range(1 if k==8 else 5):
                coords=[]
                for n in range(80):
                    x=38+n*12
                    y=passing(x,1.44 if j%2==0 else -1.44)
                    if k==8:y+=53*(1-q)
                    y+=(19*sin(n*51+j)+12*sin(n*33+j*j))*(q if k==8 else 1)
                    coords.append((x,y))
                f=int(78*u) if k==8 else int((u+j*.221)*79)%79
                with vector_layer(p.img) as d:
                    if f>1:d.line(Y,3,*coords[max(0,f-26):f+1],a=.85)
                p.ball(*coords[f],15 if k==8 else 9,Y)
        if k in (5,7,8,9):p.tag({5:'Va đập',7:'Chặn trực tiếp',8:'Khuếch tán',9:'Khuếch tán'}[k],503,1156,35,Y,sm(u,.72,.86),722,D)
