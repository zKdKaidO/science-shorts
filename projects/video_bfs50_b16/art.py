"""Pantograph from two full bars and two half bars. Projection in paper coordinates."""
from math import sin,cos,atan2,pi,hypot,sqrt
from core.minh_hoa import sm,mix,along,W,A,C
THEME=('65D9D8','132A31')
ACCENTS={1:['gấp đôi'],2:['đường tròn'],3:['khớp'],4:['hình thoi'],5:['song song'],6:['ở giữa'],7:['ngoặt'],8:['tỉ lệ']}
SFX=[dict(khung=k,t=t,am='tick',muc=-27,ly_do=why) for k,t,why in [
(1,1.4,'Kẹp bút vào thước'),(2,1.66,'Ghim tâm thước'),(3,3.95,'Bắt khớp khuỷu'),(4,8.36,'Nối khớp con thoi'),(7,12.44,'Dò vào khe đuôi'),(8,3.27,'Đặt thước đo')]]
PAPER='F5EFD9';INDIGO='15395A';BLUE='007488';CORAL='CC4233';YEL='FFE076';WOOD='E6AA56';EDGE='754222';MINT='218780'
O=(145,1065);L=425.; FISH=(454,1080);S=86
def at(a,b,t):return mix(a[0],b[0],t),mix(a[1],b[1],t)
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def vec(r,t):return r*cos(t),r*sin(t)
def elbow(t):
    # T lies exactly midway OP. The upper point on the perpendicular bisector is E.
    x,y=sub(t,O);r=hypot(x,y);h=sqrt(L**2-r*r)/r
    return (t[0]+h*y,t[1]-h*x),add(t,(x,y))
def paper(d):
    d.box(539,1018,972,850,'091C25',1,32)
    d.box(538,1007,968,846,'C2B494',1,31)
    d.box(538,999,968,845,PAPER,1,30)
    for i in range(17):
        x=94+i*55
        d.l(x,599,x,1402,'B4C3B4',2,.32)
    for i in range(15):
        y=620+i*55
        d.l(74,y,1001,y,'B4C3B4',2,.32)
    for x in [112,951]:
        d.rect(x,594,117,38,'E9D2A0',.82,.1 if x<540 else -.13)
def curve(a,b,c,e,n):
    q=[]
    for j in range(n):
        f=j/n
        q.append(at(at(at(a,b,f),at(b,c,f),f),at(at(b,c,f),at(c,e,f),f),f))
    return q
def outline(center,s):
    x,y=center
    coords=curve((-1,0),(-.72,-.65),(.09,-.57),(.54,-.15),28)
    coords+=curve((.54,-.15),(.72,-.18),(.87,-.37),(1,-.48),8)
    coords+=curve((1,-.48),(.97,-.32),(.82,-.1),(.73,0),7)
    coords+=curve((.73,0),(.82,.1),(.97,.32),(1,.48),7)
    coords+=curve((1,.48),(.87,.37),(.72,.18),(.54,.15),8)
    coords+=curve((.54,.15),(.09,.57),(-.72,.65),(-1,0),28)+[(-1,0)]
    return [(x+u*s,y+v*s) for u,v in coords]
def trace(d,p,c,w,q=1,a=1):
    n=int((len(p)-1)*q)
    if n>0:d.path(p[:n+1],c,w,a)
    if n<len(p)-1:d.l(*p[n],*along(p,q),c,w,a)
    return along(p,q)
def fish(d,center,s,color,u=1,a=1):
    pts=outline(center,s); x,y=center
    return trace(d,pts,color,max(5,s*.053),u,a)
def eye(d,center,s,color,a=1):
    x,y=center;cx=x-.58*s;cy=y-.10*s
    d.dot(cx,cy,.092*s,color,a)
    d.dot(cx-.02*s,cy-.016*s,.028*s,PAPER,a)
def dashed(d,p,q,c=INDIGO,a=1,w=4):
    n=max(3,int(hypot(*sub(q,p))/23))
    for j in range(n):d.l(*at(p,q,j/n),*at(p,q,(j+.58)/n),c,w,a)
def bar(d,p,q,small=False,a=1,ticks=True):
    dx,dy=sub(q,p);v=hypot(dx,dy)
    if v<.2:return
    n=(-dy/v,dx/v)
    def point(f,h):return add(at(p,q,f),(h*n[0],h*n[1]))
    w=25 if small else 33
    d.l(*point(0,6),*point(1,6),'695843',w+6,a*.36)
    d.l(*p,*q,'16535C' if small else EDGE,w+3,a)
    d.l(*p,*q,'57BCAD' if small else WOOD,w-2,a)
    d.l(*point(.015,-w*.32),*point(.985,-w*.32),'F9F0B9',4,a*.74)
    if ticks:
        for i in range(1,20 if not small else 10):
            t=i/(10 if small else 20)
            d.l(*point(t,w*.38),*point(t,w*(.01 if i%5==0 else .16)),INDIGO,2,a*.68)
def pin(d,p,a=1,brass=False):
    x,y=p
    d.dot(x+1,y+4,22,INDIGO,.28*a)
    d.dot(x,y,21,EDGE if brass else INDIGO,a)
    d.dot(x,y,16,'FFD576' if brass else 'C1D7D2',a)
    d.dot(x-3,y-3,11,'F5B548' if brass else '88A7AF',a)
    d.l(x-8,y+4,x+8,y-4,EDGE if brass else INDIGO,4,a)
def pen(d,p,c,a=1,roundtip=False):
    x,y=p
    d.l(x+4,y-6,x+31,y-87,'66513F',21,.26*a)
    d.l(x+4,y-17,x+22,y-95,INDIGO,23,a)
    d.l(x+4,y-16,x+22,y-95,c,18,a)
    d.l(x+4,y-38,x+14,y-86,W,4,.7*a)
    d.l(x+20,y-87,x+23,y-100,INDIGO,23,a)
    d.dot(x,y,18,INDIGO,a)
    d.dot(x,y,13,PAPER,a)
    d.dot(x,y,10 if roundtip else 7,c,a)
def ring(d,p,c=CORAL,a=1):
    d.dot(*p,31+2.6*sin(d.t*4),c,a,4)
def dimension(d,x1,x2,y,base,s,c,a):
    for x in [x1,x2]:
        d.l(x,base,x,y+9,c,3,.68*a)
        d.l(x,y-8,x,y+8,c,5,a)
    d.l(x1,y,x2,y,c,4,a)
    d.tag(s,(x1+x2)/2,y+42,34,c,a)
def first(d):
    t=d.t
    q=sm(t,1.8,5.77);r=sm(t,10.31,13.2)
    x1,x2=347,729
    a=sm(t,8.86,10.31)
    x3,x4=245,824
    p=fish(d,(x1,869),80,BLUE,q);w=fish(d,(x2,869),80,CORAL,q)
    for_y=-8*sm(t,5.77,6.11)-119*sm(t,6.28,6.94)
    p=add(p,(33.6*sm(t,5.77,6.11),for_y));w=add(w,(33.6*sm(t,5.77,6.11),for_y))
    eye(d,(x1,869),80,BLUE,sm(t,6.11,6.26));eye(d,(x2,869),80,CORAL,sm(t,6.11,6.26))
    if a>0:
        q1=fish(d,(x3,1167),80,BLUE,r);q2=fish(d,(x4,1167),80,CORAL,r)
        z=sm(t,13.20,13.49)
        p=at(p,add(q1,(33.6*z,-8*z)),a);w=at(w,add(q2,(33.6*z,-8*z)),a)
    fade=1-sm(t,13.63,14.41)
    bar(d,add(p,(-40,0)),add(w,(40,0)),a=fade)
    pen(d,p,BLUE,fade);pen(d,w,CORAL,fade)
    for x,c in [(x3,BLUE),(x4,CORAL)]:eye(d,(x,1167),80,c,sm(t,13.49,13.64))
    dimension(d,x3-80,x3+80,1288,1224,'1 lần',BLUE,1-fade)
    dimension(d,x4-80,x4+80,1288,1224,'1 lần',CORAL,1-fade)
def compass(d):
    t=d.t
    a=-.96; z=sm(t,4.04,8.04); h=sm(t,9.68,14.88)
    paths=[]
    for r,c in ((L*.5,BLUE),(L,CORAL)):
        pts=[add(O,vec(r,a+1.59*i/58)) for i in range(59)]
        trace(d,pts,c,6,z)
        paths.append(along(pts,z-.39*h+.11*h*sin(t*3.1)))
    p,q=paths
    bar(d,O,q);pin(d,O,brass=True)
    pen(d,p,BLUE,sm(t,1.9,2.64));pen(d,q,CORAL,sm(t,2.6,3.41))
    d.tag('1 lần',354,826,36,BLUE,sm(t,6.47,7.5))
    d.tag('2 lần',579,739,36,CORAL,sm(t,6.47,7.5))
    b=sm(t,9,10)
    fish(d,(784,1040),141,INDIGO,1,b*.34)
    ring(d,(894,1042),CORAL,b)
def rig(d,T,k,show=True,fade=1):
    t=d.t
    E,P=elbow(T)
    X=at(O,E,.5);Y=at(E,P,.5)
    a=sm(t,2.8,4.34) if k==3 else 1
    b=sm(t,4.46,7.07) if k==3 else 1
    if k==3:
        z=sm(t,.38,3.33)
        R=at((X[0]+10,X[1]-25),E,z)
        angle=atan2(E[1]-O[1],E[0]-O[0])
        bar(d,O,E)
        if a>0:bar(d,add(E,(64*(1-a),-68*(1-a))),add(P,(64*(1-a),-68*(1-a))),a=a)
        pen(d,X,BLUE,1-z);pen(d,E,CORAL,1-z)
        pin(d,E,a);pin(d,O,brass=True);pen(d,P,CORAL,b)
        g=sm(t,10.63,13)
        dashed(d,O,P,INDIGO,.59*g);ring(d,T,BLUE,g)
        d.tag('Điểm giữa?',T[0],T[1]+91,35,BLUE,g)
        return
    if k==4:
        a=sm(t,3.25,4.25)
        q=sm(t,5.48,8.68)
    else:a=q=1
    if k<=6:d.poly([X,E,Y,T],'70D8B3',.34*q*fade)
    bar(d,O,E,a=fade);bar(d,E,P,a=fade)
    pin(d,E,fade);pin(d,O,brass=True)
    for x,ang in ((X,.6),(Y,-.6)):
        angle=atan2(T[1]-x[1],T[0]-x[0])+ang*(1-q)
        end=add(x,vec(.5*L,angle))
        if a>0:
            bar(d,x,end,True,a*fade)
            pin(d,end,a*(1-q)*fade)
        j=sm(t,.29 if x==X else 1.06,1.42 if x==X else 2.03) if k==4 else 1
        pin(d,x,j*fade)
        if k==4:d.dot(*x,8,CORAL,j*(1-q))
    if k==4:
        h=sm(t,9.4,11.03)*(1-sm(t,13.85,15.57))
        d.path([T,X,E,Y,T],MINT,6,h)
        ring(d,T,BLUE,sm(t,13.2,14.62))
        d.tag('Hình thoi',552,1306,40,BLUE,h)
        d.tag('Đầu dò',T[0],T[1]+78,39,BLUE,sm(t,13.92,15.37))
    if k==5:
        long=sm(t,1.62,8.36)
        short=sm(t,8.71,13.54)
        for points,f,c in [([O,E,P],long,CORAL),([O,X,T],short,BLUE)]:
            where=trace(d,points,c,8,f,.96)
            d.dot(*where,15,c)
        if t>12.51:
            glow=sm(t,12.51,14.31)
            for p,e in [(X,T),(E,P)]:
                for v in [.32,.44]:
                    d.arrow(*at(p,e,v-.13),*at(p,e,v),INDIGO,7,glow)
            d.tag('Song song',538,1338,40,BLUE,glow)
    if k==6:
        h=sm(t,4.08,6.83)
        d.l(*O,*at(O,P,h),INDIGO,5)
        d.l(*O,*at(O,P,h),'5BA2B3',2)
        ring(d,T,BLUE,h)
        q=sm(t,12.23,15.24)
        if t>12.33:
            old=(390,1114);oldP=add(old,sub(old,O))
            for p,e,c in [(old,T,BLUE),(oldP,P,CORAL)]:
                d.dot(*p,13,c)
                d.l(*p,*e,c,5)
            dimension(d,390,T[0],1268,1188,'1 lần',BLUE,q)
            dimension(d,635,P[0],1268,1188,'2 lần',CORAL,q)
    probe=sm(t,13.52,14.98) if k==4 else 1
    pin(d,T,q*fade)
    if show:pen(d,T,BLUE,probe*fade,roundtip=True)
    pen(d,P,CORAL,fade)
    if k in (4,5):d.tag('Khuỷu',E[0],E[1]-60,35,INDIGO,sm(t,8.3,10.03) if k==4 else 1)
def workbook(d):
    t=d.t;k=d.k
    big=add(FISH,sub(FISH,O))
    a=sm(t,.16,1.73) if k==7 else 1
    for center,s,c in [(FISH,S,BLUE),(big,2*S,CORAL)]:
        x,y=center
        if k==7:
            d.box(x,y,2*s+39,1.48*s+35,'CFCAB6',a,9)
            d.box(x,y-4,2*s+35,1.48*s+33,'FFFCED',a,8)
            for j in [-1,1]:d.rect(x+j*.81*s,y-.74*s-9,48,18,'DFC99C',.8*a,.26*j)
    fish(d,FISH,S,BLUE,1,a)
    eye(d,FISH,S,BLUE,a)
    if k==7:
        q=.5*sm(t,8.2,12.48)+.5*sm(t,12.48,15.02)
        p=along(outline(FISH,S),q)
        z=sm(t,15.02,15.52)
        T=at(p,add(FISH,(-.58*S,-.1*S)),z)
        fish(d,big,2*S,CORAL,q)
        eye(d,big,2*S,CORAL,sm(t,15.52,15.81))
        rig(d,T,7)
        h=sm(t,11.11,12.47)*(1-sm(t,14.46,15.28))
        for x,s,c in [(FISH,S,BLUE),(big,2*S,CORAL)]:
            ring(d,add(x,(s*.73,0)),c,h)
    else:
        fish(d,big,2*S,CORAL)
        eye(d,big,2*S,CORAL)
        q=sm(t,.1,1.99)
        rig(d,at((404,1071),(311,941),q),8,True,1-q)
        z=sm(t,13.34,15.1)
        for p,s,c,label in [(FISH,S,BLUE,'1 lần'),(big,2*S,CORAL,'2 lần')]:
            x,y=p
            dimension(d,x-s,x+s,1286,y+.55*s,label,c,sm(t,1.8,4.08))
            h=sm(t,5.71,7.39)
            for X in [x-s,x-s*.58]:d.l(X,y-s*.1,X,826,c,3,h)
            d.l(x-s,826,x-s*.58,826,c,7,h)
        d.tag('Mắt tới miệng',538,729,40,INDIGO,sm(t,5.84,7.63))
        for end in [(big[0]-2*S,big[1]),(big[0]+2*S,big[1]-.96*S)]:dashed(d,O,end,INDIGO,.65*z,4)
        pin(d,O,brass=True)
        ring(d,O,INDIGO,z)
        d.tag('Chốt gốc',188,1166,34,INDIGO,z)
def draw(d):
    t=d.t;k=d.k
    paper(d)
    if k==1:first(d)
    elif k==2:compass(d)
    elif k in (7,8):workbook(d)
    else:
        if k==3:
            T=(447-73*sm(t,6.4,8.68)+135*sm(t,8.69,11.15)-54*sm(t,12,14.37),1086)
        elif k==6:
            q=sm(t,8.39,10.82)
            T=(455-65*q+103*sm(t,12.23,15.24),1086+28*q)
        else:T=(455+14*sin(t*.66),1086+12*sin(t*.76))
        rig(d,T,k)

