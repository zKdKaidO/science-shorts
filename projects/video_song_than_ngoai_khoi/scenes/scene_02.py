from .scene_01 import *

@directed
def scene(p):
    k,t,q,u=p.k,p.t,p.q,p.u
    if k in (1,12):
        a=(1-q) if k==1 else sm(u,.72,.87)
        if a<.999:
            wave=1480-1110*sm(u,.35,.63) if k==12 else 1090
            x=320+540*(q if k==12 else sm(t-p.at,0,3.6))
            h=sea(p,wave,31+53*sm(x,510,840),x,876,.29,286)
            p.dot(x,h(x),13,Y)
            arrow(p,x-145,h(x)-85,x-16,h(x)-85,Y)
        plate(p,'boat','Minh họa  ·  Zeterex24  /  CC BY-SA 4.0',1990,(.54,.63),.064,a)
    elif k in (2,3):
        f=sm(u,.76,1) if k==2 else sm(t,0,3.7)
        L=mix(724,1400,f) if k==2 else mix(1400,665,f)
        z=.95 if k==2 else mix(.92,.082,f)
        x=505+L*(.14-.24*cos(t*1.57)) if k==2 else 205+40*sin(t)
        h=sea(p,L,93 if k==2 else 54,x,922,z)
        if k==2:
            for X,c in [(510-211*z,B),(510+211*z,Y)]:
                dimension(p,X,1054,X,h(X),c,a=q)
                p.tag('Đuôi' if X<510 else 'Mũi',X,1090,30,c,q,221,C)
        else:
            for i,c in enumerate([B,Y]):
                X=x+i*L;p.l(X,727,X,h(X),c,3,q);p.dot(X,h(X),13,c,q)
            dimension(p,x,727,x+L,727,W,'Hàng trăm km',q)
            if t>4:
                with vector_layer(p.img) as d:
                    d.oval(C,504,1016,139,99,.91)
                    stamp(d,ship,504,1044,.43)
                p.l(504,h(510),504,973,W,3)
                p.tag('Tàu 100 m  ·  phóng to',511,1139,27,W,1,490,C)
    elif k==4:
        h=sea(p,1440,21,75*t,819,.48)
        with vector_layer(p.img) as d:
            d.rect('03152d',76,899,854,226,.93)
            for i in range(8):d.line('77c3db',2,(112+i*111,906),(112+i*111,1117),a=.23)
            xx=np.arange(104.,906,2)
            r=(xx-107)/800*(.21+.79*sm(t,4,9))
            yy=1015-62*np.sin(6.28*r-.65)
            d.line('78dfee',3,*zip(xx,yy+14*np.sin(115*r)+6*np.sin(260*r)+9*np.sin(87*r)),a=.84)
            d.line(Y,6,*zip(xx,yy),a=q)
        p.tag('Thời gian  →',740,1154,30,W)
    elif k==5:
        h=sea(p,1200,35,122*t,757,0,0)
        for j in range(6):
            for i in range(10):
                x=66+95*i;ph=2*pi*(x-122*t)/1200
                X=x-35*sin(ph);y=837+55*j-(5-j)*6*cos(ph)
                p.dot(X,y,6,B,sm(t-p.at,-.65+j*.31,j*.31+.4))
                p.l(x,y,X,y,B,3,.43*q)
        dimension(p,966,806,966,1128,Y,a=q)
    elif k in (6,10,11):
        if k==11:
            f=sm(t,1,5)-.53*sm(t,5.3,7)+.54*sm(t,7.4,10)
            h=sea(p,1700,101,75+694*f,1043-145*f,0,357,True)
            p.l(511,775,511,1008,Y,7)
            for j in range(11):p.l(511,783+j*20,535,783+j*20,Y,4)
            p.tag('Vạch bờ ban đầu',424,709,31,Y,1,480,C)
        else:
            f=sm(u,0,1);x=99+824*(1-(1-u)**1.86)
            if k==6:x=170+660*(1-(1-max(0,(u-.46)/.54))**2)
            val=sm(x,503,878)
            beach=276-58*sm(t,7,9)*(k==10)
            h=sea(p,1140-729*val,35+(k==10)*76*q,x,877,0,beach)
            p.dot(x,h(x),16,Y)
            arrow(p,x-55,h(x)-62,x+160-137*val,h(x)-62,Y)
            if k==6:
                floor=1176-beach*(tanh((x-652)/231)+1)*.5
                dimension(p,x,h(x)+19,x,floor,Y,a=q)
            else:
                dimension(p,x,h(x)-7,x,878,Y,a=q)
                p.tag('Tùy địa hình',441,1090,36,W,sm(u,.55,.63),514,C)
    elif k==7:
        sea(p,1630,15,42*t,1160)
        p.box(513,880,866,476,C,.91,36)
        p.tag('v ≈ √(g × h)',515,713,62,B)
        for j,(d,v,at,c) in enumerate([('4 000','198',p.at,Y),('40','19,8',5,B)]):
            a=sm(t,at-.35,at+.26);y=828+j*109
            p.tag('√(9,8 × '+d+')',333,y,49,c,a,432)
            p.tag('≈ '+v+' m/s',733,y,45,W,sm(t,at+1,at+1.5),357)
        p.tag('Độ sâu ÷ 100',303,1053,37,Y,sm(u,.59,.69))
        p.tag('Tốc độ ÷ 10',726,1053,37,B,sm(u,.8,.91))
    elif k==8:
        sea(p,900,18,41*t,1105)
        f=sm(u,.5,.77);L=577-389*f
        x=151+231*u;X=x+L
        with vector_layer(p.img) as d:
            d.rect('353949/191f30',0,891,1080,102)
            for j in range(13):d.rect('b8babb',j*93,964,51,7)
            d.rect('2a3742',493,712,8,196)
            d.rect('247865',425,687,146,59)
            for a,c in [(x,B),(X,Y)]:stamp(d,bus,a,893,.86,args=(c,))
        p.tag('BẾN',497,715,28)
        dimension(p,x,1039,X,1039,W)
        p.tag('Cách nhau 10 phút',517,1133,37,Y,q,560,C)
        p.tag('Ví dụ',159,600,27,W,1,216,C)
    else:
        f=sm(t,p.at-.45,p.at+2)
        L=mix(710,71,f);x=507-L*.5+42*sin(.88*t)
        h=sea(p,L,51,x,924)
        dimension(p,x,766,x+L,766,Y)
        for X,c in [(x,B),(x+L,Y)]:
            p.dot(X,h(X),14,c);p.l(X,766,X,h(X),c,4)
        p.tag('Khoảng cách ÷ 10',515,689,41,Y,sm(u,.51,.6),738,C)
        p.tag('Khoảng thời gian giữ nguyên',510,1091,34,W,sm(t,1,2),849,C)
