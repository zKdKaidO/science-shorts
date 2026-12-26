"""Minh họa hai kiểu dao động và hai khoảng nhận sóng theo góc tâm."""
from core.minh_hoa import *
THEME=('3F9FA2','071526')
INK='FFD275'
ACCENTS={1:['nhảy cóc'],2:['sóng P'],3:['sóng S'],7:['vùng khuất']}
SFX=[dict(khung=1,t_hh=4.6,am='click',muc=-34,ly_do='Nguồn động đất lóe lên trên bản đồ')]
X,Y,R0=515,974,346
P,S='FFD76F','66EEEE'
def pt(deg,r=R0):
    return X+r*sin(radians(deg)),Y-r*cos(radians(deg))
def arc(d,a,b,r,c,w,v):
    d.path([pt(mix(a,b,j/55),r) for j in range(56)],c,w,v)
@lru_cache(1)
def lab(root):
    with Image.open(root/'assets/ASL_facility.jpg') as im:
        o=im.crop((53,59,689,461)).convert('RGBA');o.info['scale']=1
        return o
def recording(d,y=956,a=1):
    d.box(718,y,431,307,'E2D9BC',a,13)
    for j in range(12):d.l(530+j*34,y-127,530+j*34,y+127,'9E7754',2,a*.32)
    for j in range(7):d.l(520,y-120+j*40,913,y-120+j*40,'9E7754',2,a*.32)
    for i,c in enumerate(('AF5B19','065A6C')):
        f=lambda u:exp(-((u-.51-.18*i)/.19)**2)*sin(u*143-3*d.t)*cos(24*u+d.t)
        d.path([(531+j*2.31,y-64+128*i+58*f(j/160)) for j in range(161)],c,4,a)
def source(d):
    t=d.t
    d.stars()
    if t<4.3:
        blit(d.img,lab(d.root),515,919,1,1.21+.135*sm(t,.1,4.33))
        d.tag('Trạm địa chấn',513,1283,46,W)
        d.tag('Albuquerque    ·    USGS',515,1351,31,M)
        return
    planet(d.img,X,Y,R0,t*.043)
    quake(d)
    for s in (-1,1):
        for deg in range(18,180,10):
            x,y=pt(s*deg,377)
            on=deg<104 or deg>140
            a=sm(t,5+deg*.055,5.8+deg*.055)
            d.dot(x,y,11,'7F91A9',.8,3)
            if on:
                d.dot(x,y,10,P,a)
                d.glow(x,y,31,31,P,.44*a)
        arc(d,s*104,s*140,395,'F47F72',9,sm(t,9.34,11.14))
    d.tag('Trạm nhận sóng',521,1447,43,P,sm(t,5.71,7.26)*(1-sm(t,10,11)))
    d.tag('Khoảng trống',522,1447,44,'FF9882',sm(t,11.22,12.45))
def quake(d):
    x,y=pt(0)
    d.glow(x,y,75,75,R,.58);d.dot(x,y,15,'FFE4D6')
    a=d.t%1.44/1.44
    d.dot(x,y,21+a*48,R,1-a,5)
def coil(d,yy,horizontal,color,phase,label):
    t=d.t
    d.l(124,yy,912,yy,W,3,.22)
    z=(phase*252)%1220-171
    for j in range(42):
        u=j*18.6
        h=exp(-((u-z)/124)**2)*sin((u-z)*.025)
        x=135+u+(27*h if horizontal else 0)
        y=yy+(0 if horizontal else 87*h)
        c=W if j==19 else color
        d.path([(x+12*cos(q*pi/9),y+63*sin(q*pi/9)) for q in range(19)],c,5 if j==19 else 3,.89)
        if j==19:d.ball(x,y-63,13,W)
    d.tag(label,513,yy-184,39,color)
    d.arrow(360,yy+182,647,yy+182,W,6)
def spring(d):
    k,t=d.k,d.t
    if k==2 and t<3.36:
        d.photo('Seismograph','USGS',245,964,380,380)
        recording(d,967)
        d.tag('Bản ghi địa chấn',519,1286,43,W)
        return
    if k==2:
        coil(d,986,True,P,t-4.4,'Nén và giãn')
        d.tag('Sóng P',515,1371,53,P,sm(t,13.1,15))
    elif t<8.22:
        coil(d,982,False,S,t-.32,'Rung ngang')
        for s in (-1,1):d.arrow(920,975,920,975+147*s,S,7,sm(t,1.2,2.2))
    else:
        coil(d,795,True,P,t,'Sóng P')
        coil(d,1242,False,S,t,'Sóng S')
def layers(d):
    t=d.t
    for j in range(2):
        xc=292+450*j
        a=1 if j==0 else sm(t,9.65,11.4)
        c='EA907B' if j==0 else '63C8FC'
        d.tag(('Cao su','Chất lỏng')[j],xc,685,46,c,a)
        for row in range(6):
            dx=56*sin(2.28*t-.33*row)*(1-row*.15) if j==0 else 61*sin(2.28*t)*exp(-row*1.76)
            y=813+row*77
            d.box(xc+dx,y,342,73,c,.24*a)
            for i in range(5):d.ball(xc+dx+(i-2)*66,y,27,c,a)
            if row==0:
                d.arrow(xc+dx,y-65,xc+dx+84*cos(2.28*t),y-65,W,7,a)
        d.tag(('Kéo lớp dưới','Trượt qua nhau')[j],xc,1341,36,W,a)

def shallow(deg):
    a,b=pt(0),pt(deg)
    pts=[]
    for i in range(19):
        u=i/18
        h=1-.086*4*u*(1-u)*(abs(deg)/104)**2
        pts.append((X+h*(mix(a[0],b[0],u)-X),Y+h*(mix(a[1],b[1],u)-Y)))
    return pts
def ray(d,points,c,v):
    if v<=0:return
    steps=(len(points)-1)*min(v,1.)
    pts=points[:1+int(steps)]+[along(points,v)]
    d.path(pts,c,4,.85)
    d.dot(*pts[-1],7,c)
    if v>.98:
        d.dot(*along(points,(d.t*.38)%1),7,W,.88)
def cut(d):
    k,t=d.k,d.t
    d.dot(X,Y,R0,'357697')
    d.dot(X,Y,R0-9,'725045')
    for j in range(6):d.dot(X,Y,R0-26*j-18,'704338' if j%2 else '915543',.35)
    d.dot(X,Y,R0*.545,'A33319')
    d.dot(X,Y,R0*.545,'FF9F4C',1,6)
    d.glow(X,Y,269,269,'FF7138',.52)
    d.dot(X,Y,R0*.191,'FFE1A2')
    if k in (5,6,7):
        for s in (-1,1):
            for j,deg in enumerate((39,74,103)):
                if k==6:continue
                ray(d,shallow(s*deg),S if k==5 else P,sm(t,.36+.91*j,2.23+1.24*j))
    else:
        for j,deg in enumerate((40,73,103)):
            ray(d,shallow(-deg),S,sm(t,0,2))
            ray(d,shallow(deg),P,sm(t,2,4))
    for s in (-1,1):
        if k==5 or k==8 and s<0:
            for deg in (14,34,49):
                q=sm(t,5.4,7.95) if k==5 else sm(t,.5,2.3)
                p=pt(deg*s,R0*.545)
                ray(d,[pt(0),p],S,q)
                d.dot(*p,11,'FFB1AD',sm(q,.8,1),4)
            a=sm(t,7.75,9.85) if k==5 else sm(t,1,2.5)
            arc(d,s*104,s*180,381,'FF8C83',10,a)
        else:
            for j,(deg,i) in enumerate(((142,43),(153,34),(162,24))):
                q=sm(t,.6+j*1.6,6.33+j*2.19) if k==6 else sm(t,1.6,4.6)
                pts=[pt(0),pt(i*s,R0*.545),pt((deg-i)*s,R0*.545),pt(deg*s)]
                ray(d,pts,P,q)
                for m in (1,2):d.dot(*pts[m],9,W,sm(q,m/3,m/3+.1),3)
            if k in (7,8):arc(d,s*104,s*140,381,'FF8D7C',12,sm(t,4.14,6))
        for x in range(20,180,10):
            yes=x<104 or (x>140 and (k in (6,7) or k==8 and s==1))
            d.dot(*pt(s*x,377),6,W,.77 if yes else .25)
    quake(d)
    if k==5:d.tag('S   /   Dừng ở lõi ngoài',520,1447,45,S,sm(t,7.06,8.74))
    elif k==6:d.tag('P   /   Đổi hướng',523,1447,46,P,sm(t,6.28,8.21))
    elif k==7:
        d.tag('Vùng khuất sóng P trực tiếp',510,1424,43,'FFA183',sm(t,5,7.2))
        d.tag('Khoảng 104° – 140°',512,1483,40,W,sm(t,6.45,7.93))
    else:
        d.tag('S',218,663,49,S,bg=D);d.tag('P',816,663,49,P,bg=D)
        a=sm(t,6,8.5)
        d.tag('Lõi ngoài lỏng',520,1099,35,W,a,bg='762F27')
        d.tag('Lõi trong rắn',521,976,34,'FFDB94',a,bg='412C2B')
        d.tag('Hai vùng khuất',519,1450,47,W,sm(t,11.79,13.72))
def draw(d):
    if d.k==1:source(d)
    elif d.k in (2,3):spring(d)
    elif d.k==4:layers(d)
    else:cut(d)
