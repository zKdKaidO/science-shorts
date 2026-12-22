from .scene_01 import *
@directed
def scene(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    bed(p,'070c21/20405e/050920',('136293',657,824,766,693,.62,3))
    if (k==1 and u>.57) or (k==4 and u>.44) or (k==11 and u>.42):
        credit(p,'water','Kevin Ford trên ISS',1830,.514,.515)
    elif k==1:
        a=sm(t,p.at,p.at+1.93)
        with vector_layer(p.img) as d:
            stamp(d,fog,0,0,a=sm(t,.5,3))
            if a>.01:
                x=246+504*a
                def trail(v):return 902-53*sin(pi*(v-246)/504)
                for j in range(7):
                    z=np.linspace(246,x,37)
                    pts=[(v,trail(v)+(j-3)*11+1.6*sin(v*.04+j)) for v in z]
                    d.line('214a61',14,*pts,a=.78)
                for w in range(15):
                    loc=247+w*32
                    if loc<x-9:stamp(d,water,loc,trail(loc)+44,.056+.05*sin(w*5))
                stamp(d,water,x,trail(x),.41+.64*a,a=a)
                with d.group(x,trail(x)+15,r=-.51):
                    d.shape('df8d68/fdd4ac/a65446',(-41,354),(-39,48),(-36,-32,39,-35,39,50),(59,354),k=1,a=sm(a,0,.1)*(1-sm(a,.73,1)))
        model(p)
    elif k==2:credit(p,'exercise','Mark Vande Hei  ·  ISS',1510,.5,.498)
    elif k==3 or (k==5 and u<.45):
        if k==5:
            pipe(p,[(599,968),(599,1070),(844,1070),(844,1010)],t,a=q)
            reservoir(p,844,896,.06+.74*sm(u,.14,.46))
            p.tag('Nước',831,674,33,B,q)
            p.tag('Khí ra',523,681,30,W,q)
            mist(p,620,749,810,627,q)
        with vector_layer(p.img) as d:
            stamp(d,rotor,202,865,.84,t*2.1)
            stamp(d,collector,493,722)
            for j in range(8):
                s=.12+.33*sin(j)**2
                stamp(d,water,505+j*71%149,762+j*43%205,s,a=q)
        mist(p,271,865,515,868)
        p.tag('Hơi ẩm',305,1029,33,W)
        if k==3:p.tag('Mặt lạnh',582,1101,34,B)
        model(p)
    elif k==4:
        with vector_layer(p.img) as d:
            d.rect(M,132,675,704,123)
            d.rect(M,645,701,191,145,k=1)
            d.oval('092132',740,846,96,25)
            d.rect(M,182,1105,717,49)
            stamp(d,water,739,862+214*((t*.84)%1)**2,.38)
        model(p,'Trên mặt đất  ·  mô phỏng',358)
        arrow(p,589,884,589,1044,B,w=8)
    elif k in (5,6):
        pipe(p,[(282,825),(282,705),(812,705),(812,785)],t,a=.13)
        reservoir(p,282,904,.77-.27*q,Y)
        reservoir(p,812,904,.05+.33*q if k==6 else .23)
        if k==6:
            mist(p,292,815,379,704,q);mist(p,385,705,665,705,q)
            with vector_layer(p.img) as d:
                stamp(d,collector,629,643,.52)
                stamp(d,water,785,736+(t*.89%1)*127,.31,a=q)
                for j in range(14):
                    d.oval('fff8d3',211+j*53%130,992-(j*47+t*66)%(121-29*q),8,8,.94*q)
            p.tag('Giảm áp',283,1116,31,Y,q)
            p.tag('Làm lạnh',798,1116,31,B,q)
        else:
            p.tag('Nhánh khác',286,1116,32,Y,sm(u,.75,.96))
            p.tag('Từ không khí',798,1116,31,B)
        model(p)
    elif k==7 and u<.46:credit(p,'bag','Matthias Maurer  ·  Túi BPA',1152,.54,.518)
    elif k==8 and u<.27:credit(p,'repair','Kayla Barron  ·  Bộ lọc BPA',1567,.49,.52)
    elif k in (7,8):
        with vector_layer(p.img) as d:
            with d.group(274,687):
                d.shape('c0d4da/3c6985',(45,0),(192,0),(232,50),(232,339),(17,339),(2,51))
                d.rect('454059/724423',29,52,176,267)
                for j in range(36):
                    x=49+j*39%144;y=95+j*71%205
                    d.rect('ffdf80',x,y,11,11)
                    if j%2:stamp(d,water,x+10,y-17,.21,a=1-q*.52 if k==8 else 1)
                d.rect('f4ffff/3ebade',212,37,14,276)
            if k==8:
                stamp(d,collector,727,705)
                stamp(d,rotor,151,861,.5,t*1.6)
        if k==8:
            mist(p,496,849,764,850)
            arrow(p,106,750,269,749,Y)
            p.tag('Khí khô',159,710,29,Y)
            p.tag('Bộ thu ẩm',795,1096,35,B,q)
        else:
            p.tag('Cặn',761,805,43,Y);p.tag('Nước còn lại',772,962,34,B,q)
            p.l(495,889,637,950,B,4,q)
        p.tag('Màng',514,1095,31,W)
        model(p)
    elif k==9:
        back=sm(t,p.at-2.6,p.at-.82)*(1-sm(t,p.at+1,p.at+1.7))
        ok=sm(t,p.at+1.58,p.at+2.34)
        with vector_layer(p.img) as d:
            stamp(d,collector,126,713)
        pipe(p,[(302,874),(532,874)],t)
        pipe(p,[(530,875),(530,1083),(216,1083),(216,1044)],t,Y,back)
        pipe(p,[(537,876),(788,876)],t,B,.1+.9*ok)
        p.dot(531,875,80,D)
        p.dot(531,875,76,Y if back>.1 else B,1,6)
        p.tag('Kiểm',531,872,32,W)
        p.tag('Xử lý lại',382,1149,32,Y,back)
        reservoir(p,816,857,.05+.73*sm(t,p.at+1.82,p.end))
        p.tag('Đạt',804,668,37,B,ok)
        p.tag('Chưa đạt',523,705,35,Y,back)
        model(p)
    else:
        n=int(98*sm(u,.15,.62)) if k==10 else 98
        with vector_layer(p.img) as d:
            for j in range(100):
                x=293+j%10*48;y=640+(j//10)*49
                if j<n:stamp(d,water,x,y,.36)
                else:d.oval('445875',x,y,17,17)
        p.tag('NASA  ·  Toàn hệ thống',506,578,28,B)
        p.tag('100 − 98 = 2',507,1145,51,Y,sm(u,.68,.91) if k==10 else 1)
