"""Tia trong vòi nước và khúc xạ tại mặt phân cách nước / không khí."""
from math import pi, sin, cos, asin, atan, tan, sqrt, hypot
from core.minh_hoa import A,C,W,B,sm,mix,col
THEME=('6DF7F0','071923')
H='FFE172'; AQUA='91F5FB'; DEEP='123C51'; EDGE='398BAD'

def oval(d,x,y,w,h,c,a=1):
    for j in range(12):
        sx=cos(j*pi/12); sx1=cos((j+1)*pi/12)
        sy=sin(j*pi/12); sy1=sin((j+1)*pi/12)
        d.img.quad((x+w*sx,y-h*sy),(x+w*sx1,y-h*sy1),
                   (x+w*sx1,y+h*sy1),(x+w*sx,y+h*sy),col(c),a)

def light(d,pts,progress=1,a=1):
    z=(len(pts)-1)*progress
    if z<.002 or a<.01:return
    for j,(p,q) in enumerate(zip(pts,pts[1:])):
        f=min(1,z-j)
        if f<=0:break
        e=(mix(p[0],q[0],f),mix(p[1],q[1],f))
        d.l(*p,*e,'FF9B37',32,.13*a);d.l(*p,*e,H,13,.42*a);d.l(*p,*e,'FFF6AE',5,a)
        for k in range(3):
            u=((d.t*.92+.333*k)*1.04)%1
            if u<f:
                x,y=mix(p[0],q[0],u),mix(p[1],q[1],u)
                d.dot(x,y,5,W,a)
    d.glow(*e,44,44,H,.83*a); d.dot(*e,7,W,a)

def lamp(d,x,y,a=1):
    d.box(x-27,y,149,75,'111F27',a,17)
    d.l(x-85,y-27,x+16,y-27,'627686',10,a)
    d.box(x-4,y-38,32,12,'FF8454',a,4)
    for i in range(5):d.l(x-88+i*12,y-15,x-94+i*12,y+23,'3B4C5C',6,a)
    d.poly([(x+18,y-35),(x+56,y-52),(x+56,y+52),(x+18,y+35)],'D59345',a)
    d.l(x+52,y-48,x+52,y+48,'FCBD64',13,a)
    d.l(x+59,y-42,x+59,y+42,H,8,a)
    d.glow(x+64,y,93,63,H,.8*a)

def vessel(d,a):
    d.box(355,858,225,445,'316278',a,33)
    d.box(355,855,212,430,'103445',a,25)
    d.box(355,899,196,319,'135979',a,20)
    d.rect(355,777,196,78,'176885',a)
    oval(d,355,743,99,17,'56BEDA',a)
    oval(d,355,738,94,12,'2F8AA4',a)
    for i in range(10):
        X=320+73*sin(i*27.35)
        Y=772+(i*41-d.t*24)%231
        d.dot(X,Y,2+i%4,AQUA,.5*a,1.5)
    for i in range(7):d.l(415-(17 if i%2 else 0),785+38*i,441,785+38*i,W,4,.7*a)
    d.l(275,671,275,998,W,9,.39*a); d.l(290,677,290,930,W,3,.36*a)
    d.l(268,638,442,638,AQUA,19,a)
    oval(d,355,632,98,10,'183C4A',a)
    d.l(264,1062,444,1062,'599DBB',14,a)
    d.box(479,856,77,64,'85A4B2',a,7)
    d.rect(482,856,80,42,'298CAE',a)
    d.l(508,826,508,886,'D0ECF1',10,a)

def bowl(d,x,y,a):
    d.glow(x,y+98,235,23,'0C1017',a)
    d.box(x,y+91,128,22,'348C92',a,7)
    d.poly([(x-158,y-5),(x+158,y-5),(x+130,y+55),(x+70,y+87),(x-70,y+87),(x-130,y+55)],'62BFC0',a)
    d.poly([(x-158,y-5),(x-75,y),(x-37,y+86),(x-70,y+87),(x-130,y+55)],'B9F5E4',a)
    d.poly([(x+78,y),(x+158,y-5),(x+130,y+55),(x+70,y+87),(x+42,y+87)],'367A8D',a)
    oval(d,x,y,162,36,'ECFDF3',a); oval(d,x,y-1,152,28,'285F78',a)
    oval(d,x,y+9,132,15,'66BBD5',a)

def scene_table(d,a=1):
    k=d.k; u=d.u; t=d.t
    fall=sm(u,.26,.58) if k==1 else 1
    f=sm(u,.61,.81) if k==2 else 1
    y=1132+183*fall
    x=515+sqrt((y-856)/.0048)
    d.l(124,1090,489,1090,'255267',21,a)
    d.l(112,1081,498,1081,'4C8A96',6,a)
    d.l(173,913,173,1070,'466579',27,a)
    lamp(d,160,856,a);vessel(d,a)
    light(d,[(221,856),(519,856)],a=a)
    bowl(d,x,y,a)
    if f>.001:
        pts=[(514+(x-514)*i*f/22,856+.0048*((x-514)*i*f/22)**2) for i in range(23)]
        d.path(pts,'3E92B3',48,a)
        d.path(pts,'0D648E',36,a)
        d.path([(X+7,Y-8) for X,Y in pts],AQUA,4,a)
        d.path(pts,H,11,.56*a)
        for j in range(22):
            h=((t*.88+j/22)%1)**1.2*f
            X=514+(x-514)*h
            Y=856+.0048*((x-514)*h)**2
            d.dot(X+9*sin(2*j),Y+9*cos(2*j),2+j%3,'FFFCC2',a)
        splash=sm(f,.88,1)*a
        d.glow(x,y,112,70,H,splash);oval(d,x,y,47,9,H,splash); d.dot(x,y,9,W,splash)
        for j in range(12):
            h=(t*1.7+j*.314)%1
            d.dot(x+(1 if j%2 else -1)*(35+5*j)*h,y-4*h*(1-h)*(32+j*3),4,AQUA,(1-h)*splash)
    if k==1:
        d.arrow(940,1100,940,1230,C,6,sm(u,.15,.25)*(1-sm(u,.53,.66)))
        ring=sm(u,.60,.69)*(1-sm(u,.9,.96))
        d.dot(x,y,70+7*sin(t*5),A,ring,4)
    if k==2:
        card=1-sm(u,.56,.64)
        X=706;Y=856-240*(1-card)
        d.box(X,Y,68,229,'F0F3DD',card,8)
        d.l(X-34,Y-100,X-34,Y+100,'8FA6B7',6,card)
        light(d,[(519,856),(673,856)],sm(u,.2,.38),card)
        d.glow(679,856,76,78,'FF9226',card*sm(u,.28,.49))
        d.dot(682,856,15,H,card*sm(u,.3,.49))

def interface(d):
    k=d.k;t=d.t;u=d.u
    x=520;y=989
    r=1.333
    crit=asin(1/r)
    angle=mix(.055,crit-.0008,sm(u,.18,.92)) if k==4 else mix(crit-.0008,1.10,sm(u,.02,.30))
    d.box(540,1180,890,380,'104665',1,37)
    d.rect(540,1035,890,90,'104665')
    d.l(95,y,985,y,'6BD7E3',7)
    d.glow(508,1029,425,243,'1583BB',.44)
    d.tag('Không khí',221,666,33,'96C8DD')
    d.tag('Nước',209,1304,34,AQUA)
    for j in range(-14,14):
        if k!=5 or j not in (-11,-10,-9,-8):d.l(x,y+j*25,x,y+j*25+10,W,3,.56)
    d.path([(x-127*sin(angle*i/18),y+127*cos(angle*i/18)) for i in range(19)],H,4)
    p=(x-343*sin(angle),y+343*cos(angle))
    q=(x+343*sin(angle),y+343*cos(angle))
    d.l(*p,x,y,H,8)
    light(d,[p,(x,y)],1)
    if angle<crit:
        b=asin(min(1,r*sin(angle)))
        e=x+387*sin(b),y-387*cos(b)
        light(d,[(x,y),e],1)
        d.arrow(x+166*sin(b),y-166*cos(b),x+208*sin(b),y-208*cos(b),H,7)
        d.path([(x+108*sin(b*i/18),y-108*cos(b*i/18)) for i in range(19)],AQUA,4)
    T=.16 if k==4 else sm(u,.014,.089)
    light(d,[(x,y),q],1,T)
    if k==5:
        d.path([(x+127*sin(angle*i/18),y+127*cos(angle*i/18)) for i in range(19)],AQUA,4,sm(u,.34,.5))
        d.arrow(x+153*sin(angle),y+153*cos(angle),x+212*sin(angle),y+212*cos(angle),H,8,sm(u,.33,.41))
        d.tag('Góc tới = góc phản xạ',545,751,38,AQUA,sm(u,.56,.65))
    d.glow(x,y,102,92,'FFCC64',.7)

def stream(d,mode,a=1):
    k=d.k; u=d.u; t=d.t
    # Upper and lower surfaces follow the same parabolic envelope.
    # Each segment is intersected with both surfaces and reflected on the first hit.
    x0=112; y0=729; h=53 if k!=3 else 90
    scale=.00087 if k!=3 else .00072
    L=838
    def surf(x,b=0):
        return x0+x,y0+scale*x*x+b
    cut=1-.31*sm(u,.57,.83) if k==7 else 1
    pts=[surf(L*j*cut/34) for j in range(35)]
    if mode=='fiber':
        d.path(pts,'143A51',138,a);d.path(pts,'438DA7',123,a)
    for p,q in zip(pts,pts[1:]):
        d.img.quad((p[0],p[1]-h),(q[0],q[1]-h),(q[0],q[1]+h),(p[0],p[1]+h),col('195779'),a)
    d.path([(x,y-h) for x,y in pts],AQUA,5,a)
    d.path([(x,y+h) for x,y in pts],'4CB5CF',6,a)
    d.path([(x,y-h+9) for x,y in pts],AQUA,3,.32*a)
    if mode!='fiber':
        for j in range(26):
            z=(j*.057+t*.27)%1
            xx,yy=surf(L*z*cut,(h-9)*sin(j*2.19))
            d.dot(xx,yy,3+j%5,'B8F1F5',.51*a,2)
    m=0; x=0;y=0
    if mode=='fiber':m=.17
    path=[surf(0)]
    for j in range(24):
        choices=[]
        for q in (-h,h):
            disc=m*m+4*scale*(y-m*x-q)
            if disc<0:continue
            for X in ((m+sqrt(disc))/(2*scale),(m-sqrt(disc))/(2*scale)):
                if X>x+.1:choices.append(X)
        X=min([L*cut]+choices)
        y+=m*(X-x);x=X
        path.append((x0+x,y0+y))
        if X>=L*cut-.001:break
        m=tan(2*atan(2*scale*x)-atan(m))
    if k==3:
        p=path[1]
        light(d,path[:2],sm(u,.03,.46),a)
        d.dot(*p,41+5*sin(t*4),H,a*sm(u,.32,.55),4)
        for j in range(8):
            xx=p[0]+27+j*35
            d.l(xx,p[1],xx+16,p[1],W,4,a*sm(u,.64,.92))
        d.tag('?',p[0]+311,p[1],47,H,a*sm(u,.74,.91))
    else:
        progress=sm(u,.02,.76) if k==6 else 1
        light(d,path,progress,a)
        for j,p in enumerate(path[1:-1]):
            d.dot(*p,11,H,a*sm(progress,(j+.73)/(len(path)-1),(j+1)/(len(path)-1)),3)
    if k==7:
        pt=surf(393,-18)
        for i in (-1,0,1):
            d.arrow(*pt,651+90*i,688+26*i*i,H,5,sm(u,.26,.6),sm(u,.33,.56))
        d.glow(*pt,76,73,A,.65*sm(u,.21,.39))
        d.dot(*pt,20,AQUA,sm(u,.21,.39),4)
        for j in range(12):
            p=(d.t*.62+.23*j)%1
            xx,yy=surf(L*(cut+(1-cut)*p),32*sin(5*j))
            d.ball(xx+sin(j)*21,yy,7+9*(j%3==1),'53A6D8',sm(u,.57,.83))
    if mode=='fiber':
        d.path([(380,730),(416,625),(509,625)],C,3,a)
        d.tag('Vỏ',559,623,34,C,a)
        d.path([(588,933),(511,1080),(420,1080)],H,3,a)
        d.tag('Lõi',369,1080,34,H,a)
    elif k==6:
        ring=sm(u,.25,.35)*(1-sm(u,.66,.86))
        p=path[1]
        d.dot(*p,73+9*sin(t*2),H,ring,4)
    if mode!='fiber':
        d.box(103,729,35,2*h+20,'BFDFE4',a,5)
        d.l(86,729,119,729,H,8,a)

def draw(d):
    if d.k in (1,2):scene_table(d)
    elif d.k in (4,5):interface(d)
    elif d.k==8:
        m=sm(d.u,.29,.405)
        if m<1:scene_table(d,1-m)
        if m>0:stream(d,'fiber',m)
    else:stream(d,'jet')

ACCENTS={1:['đốm sáng'],2:['ngang tầm đèn'],3:['mặt trên'],4:['góc'],5:['phản xạ toàn phần'],6:['đoạn thẳng'],7:['bọt'],8:['sợi quang']}
SFX = [
    dict(khung=1,t=7.52,am="shimmer",muc=-35,ly_do="Đốm sáng tới bát khi hạ bát"),
    dict(khung=5,t=2.91,am="shimmer",muc=-34,ly_do="Đường ló biến mất sau khi qua góc giới hạn"),
    dict(khung=8,t=5.34,am="shimmer",muc=-35,ly_do="Chuyển mốc từ bát sang lõi sợi quang")
]
