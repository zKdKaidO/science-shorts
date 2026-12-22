from .scene_01 import *
@directed
def scene(p):
    k,t=p.k,p.t
    bed(p,'04081c/141637/050718')
    if k==1:
        iss(p,4+min(6.02,t)+max(0,t-8.1),2114)
        return
    if k==11:iss(p,28.55+t,2048);return
    if k==6 and t<3.2:iss(p,17+t);return
    if k==10 and (t<5.05 or t>10.84):
        iss(p,1.33+t if t<5.05 else 23.92+(t-10.84),2210)
        return
    with vector_layer(p.img) as d:stamp(d,stars,0,0)
    if k==2:
        with vector_layer(p.img) as d:
            d.oval('ff8435',-24,865,393,460,.96,3)
            d.oval('fff895/ff922e',-69,861,219,224)
            for j in range(4):
                r=186+31*j
                for a in (-1,1):
                    d.line('66d8df',3,(676,774),(676+94*a,683-j*36,676+r*a,704-j*28,676+r*a,866),(676+r*a,1022+j*34,676+94*a,1056+j*33,669,965),a=.72)
        p.glow(678,876,415,382,B,.51)
        p.ball(678,876,117,'418cbc')
        with vector_layer(p.img) as d:
            d.shape('88aa8a/466980',(586,835),(638,789),(682,810),(709,858),(657,855),(622,904))
            d.shape('70adaa/235567',(673,899),(719,887),(741,921),(698,978))
        for j in range(7):
            y=646+71*j
            p.flow([(108,y),(298,y),(421-25*cos(j),y+33*(j-3))],T,4,6,.26,sm(t,5.32,6.36))
        p.tag('Từ trường',702,1144,37,G,sm(t,7.86,8.33))
        model(p,'Sơ đồ',149)
    elif k==3:
        with vector_layer(p.img) as d:
            d.oval('61badd',514,1732,942,850,.8,3)
            d.oval('618ebf/162351',514,1732,882,718)
        for j in range(6):
            v=np.linspace(0,1,73)
            a=list(zip(865+27*j-(415+35*j)*np.sin(v*1.81),600+421*v))
            p.path(a,'63e4d4',3,.51)
            if j==2:
                x,y=along(a,sm(t,.75,5.48))
                gas(p,a[-1][0],1008,54,sm(t,5,5.77))
                p.glow(x,y,145,155,B,1-sm(t,4.9,5.53));p.dot(x,y,16,W,1-sm(t,4.98,5.67))
        model(p,'Đường sức · Mô phỏng',275)
        p.tag('Vùng cực',414,1121,42,B,sm(t,3.55,4.45),330,N)
    elif k in (4,5):step(p)
    elif k==6 or k==9 and t>7.74 or k==10:
        surface(p.img,AIR,t=float(t),red=sm(t,5.04,6.49) if k==6 else 1.)
        model(p,'Mô phỏng',178)
        if k==6:
            p.l(190,913,190,1087,W,5)
            for y in (913,1087):p.l(175,y,216,y,W,6)
            p.tag('≈ 100 km',382,957,44,G,p.q,292,N)
            p.tag('Cao hơn',735,744,43,R,sm(t,6.2,7.45),280,N)
        if k==10:
            for j,x in enumerate((335,698)):
                arrow(p,x,650,x,806+192*j,W,sm(t,5.15+j*1.4,7.13+j*1.67))
            p.tag('Nhiều năng lượng hơn',667,1088,37,W,sm(t,7,8),520,N)
    elif k==7:
        for j,x in enumerate((302,746)):
            p.tag(('Phát sáng','Va chạm')[j],x,697,42,(R,B)[j],1,356,N)
            dial(p,x,884,min(.97,t*.08),R if j==0 else B)
            gas(p,x,884,34,.6)
        if t>8.97:
            p.tag('Chờ phát đỏ thường lâu hơn phát xanh',512,1114,41,W,sm(t,9,11),841,N)
        model(p,'So sánh thời gian',238)
    else:chamber(p)
