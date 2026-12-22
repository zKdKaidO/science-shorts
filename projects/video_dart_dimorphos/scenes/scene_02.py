from .scene_01 import *

@directed
def scene(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    bed(p,'070917/152747/060915')
    p.stars()
    if k in (1,2):
        seq=[('last','−1 s'),('rocks','−2 s'),('whole','Dimorphos'),('both','Hệ đôi')]
        if k==2:seq=seq[::-1]
        a=(int(t>5.28)+int(t>6.79)+int(t>8.82)) if k==1 else (int(t>1.81)+int(t>3.16)+int(t>4.47))
        if k==2 and t>5.18:
            system(p);model(p,'Hệ đôi  ·  mô phỏng',285);return
        name,tag=seq[a]
        plate(p,name,'DRACO  ·  NASA / Johns Hopkins APL',642,lock=True,y=846)
        p.tag(tag,510,603,33,W,1,600,'0a1430')
        if name=='last':p.tag('Phần chưa truyền',508,892,44,W,sm(t,1.2,1.8))
    elif k in (3,10):
        system(p)
        model(p,'Mô phỏng  ·  chênh lệch phóng đại' if k==10 else 'Mô phỏng',411 if k==10 else 180)
    elif k in (4,5):
        f=sm(u,.48,.96) if k==4 else sm(u,.02,.418)
        x=132+789*f
        def h(z):return 929+132*exp(-((z-319)/35)**4)+132*exp(-((z-760)/35)**4)
        width=132 if k==4 else 0
        def g(z):return 929+127*exp(-((z-(777 if k==4 else 319))/45)**4)+(k==5)*127*exp(-((z-760)/45)**4)
        p.tag('Độ sáng',221,886,27,B)
        p.arrow(119,1103,924,1103,W,4)
        p.tag('Thời gian',818,1144,29,W)
        sep=(1-(g(x)-929)/127)
        p.glow(477,740,234,215,'a2dfff',.89)
        p.ball(477,740,80,'efe2c8')
        p.ball(477+(145+144*(1-f))*sep,740,34,'b3bad2')
        if x>151:
            with vector_layer(p.img) as d:
                d.line(B,7,*[(z,g(z)) for z in range(132,int(x),3)])
            p.dot(x,g(x),12,Y)
        if k==5:
            p.l(319,884,760,884,Y,5,q)
            for z in [319,760]:p.l(z,856,z,1060,Y,4,q)
            p.tag('Một vòng',541,883,35,Y,q,397,'091024')
        model(p,'Đường sáng minh họa',308)
    elif k in (6,9):
        a=sm(t,1,5.3) if k==6 else 1
        e=sm(u,.76,1) if k==6 else sm(u,.23,.76)
        x=371-47*e
        with vector_layer(p.img) as d:
            stamp(d,asteroid,x,869,1.14,.11*t)
            if k==6 and a<1:stamp(d,craft,970-433*a,869,.74)
            if e>0:jet(d,t,x+112,870,e)
        if k==6:
            arrow(p,x,688,x+328-173*a,688,B);p.tag('Dimorphos',308,1064,32,B)
            arrow(p,871,1060,597,1060,Y,a=q)
            p.tag('DART',744,1124,34,Y,q)
        else:
            arrow(p,477,714,810,714,Y,a=sm(u,.18,.45))
            p.tag('Đá văng',683,646,38,Y,sm(u,.18,.45))
            arrow(p,553,1030,243,1030,W)
            arrow(p,553,1111,169,1111,Y,a=q)
            p.tag('Cú đâm',721,1030,35)
            p.tag('Cú giật',721,1111,35,Y,q)
        model(p)
    elif k in (7,11):
        frame=film(p,0,53,sm(u,.065,.94) if k==7 else sm(u,.06,.77))
        plate(p,frame,'Hubble  ·  NASA, ESA, J.-Y. Li (PSI), A. Pagan (STScI)',1912)
        p.tag('Sau va chạm  ·  Tua nhanh',510,603,29,B)
    elif k==8:
        bed(p,'091328/2c6179/0f1828')
        a=sm(t,5.91,8.56) if u<.724 else sm(u,.75,.968)
        z=.67 if u<.724 else 1.
        x=465-182*z*a
        with vector_layer(p.img) as d:
            d.rect('abcdd5/406684/121833',0,1014,1080,330)
            for i in range(13):d.line('c0ecff',2,(84*i,1014),(131*i-253,1270),a=.35)
            stamp(d,cart,x,936)
            stamp(d,sack,561+361*a*z,792-138*sin(a*pi)+159*a,1,-a*2.1)
        arrow(p,460,1101,x,1101,B,f=a,a=a)
        arrow(p,622,717,855,717,Y,f=a,a=a)
        model(p,'Xe trượt  ·  mô phỏng',293)
