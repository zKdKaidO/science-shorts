"""Cơ cấu bốn khâu có hai khớp cố định, dây kéo và thanh chống."""
from core.minh_hoa import *

THEME = ('84E9B9','10242C')
INK='FFDE72'
DARK='0C1E29'
SUN='FFD260'
SEA='69DAED'
RED='FF8268'
WOOD='CE8452'
REF='94BDAD'

def lerp(p,q,f):
    return mix(p[0],q[0],f),mix(p[1],q[1],f)

def bar(d,p,q,z,a=1,c=WOOD):
    if a<=0:return
    x,y=p
    X,Y=q
    b=atan2(Y-y,X-x)
    co,si=cos(b),sin(b)
    def shift(t,h):
        u,v=lerp(p,q,t)
        return u-h*z*si,v+h*z*co
    d.l(x+1,y+6*z,X+1,Y+6*z,'6A3722',52*z,a)
    d.l(*p,*q,c,48*z,a)
    d.l(*shift(.01,-17),*shift(.99,-17),'FFE3B7',7*z,.73*a)
    d.l(*shift(.02,13),*shift(.98,13),'572B27',3*z,.52*a)
    for i,j,h in [(.12,.38,-8),(.16,.23,6),(.48,.9,1),(.42,.69,9),(.67,.81,-8),(.85,.91,6)]:
        d.l(*shift(i,h),*shift(j,h+1),'734131',2.6*z,a*.45)
    d.dot(*shift(.32,4),6*z,'723523',a*.4)
    d.dot(*shift(.32,4),3*z,c,a)

def pin(d,p,z,w=1,b=-.68):
    x,y=p
    d.dot(x,y,21*z,'644440',w)
    d.ball(x,y-1*z,17*z,'F6E5C5',w)
    d.l(x-10*z*cos(b),y-10*z*sin(b),x+10*z*cos(b),y+10*z*sin(b),DARK,5*z,w)

def cable(d,p,q,z,L,part=1):
    if part<=0:return
    # Sag of a parabolic cord. Solve for its drop while holding rest length.
    x,y=p
    X,Y=q
    n=28
    h=0
    if L-hypot(X-x,Y-y)>.018:
        lo,hi=0,L/2
        for _ in range(13):
            m=(lo+hi)/2
            arc=sum(hypot(X-x,Y-y+4*m*(1-(2*j+1)/n)) for j in range(n))/n
            if arc<L:lo=m
            else:hi=m
        h=(lo+hi)/2
    path=[]
    for i in range(n+1):
        f=part*i/n
        path.append((mix(x,X,f),mix(y,Y,f)+4*f*(1-f)*h))
    d.path(path,'7E4738',17*z)
    d.path(path,SUN,11*z)
    for i in range(0,n,2):
        d.l(*path[i],*lerp(path[i],path[i+1],.47),'FFF4C5',5*z)
    d.dot(*path[-1],10*z,W)

def padlock(d,x,y,z,f):
    if f<=0:return
    y-=(1-f)*126*z
    d.l(x-28*z,y,x+34*z,y,'A6B1A6',18*z,f)
    d.dot(x-21*z,y,12*z,'49636C',f)
    x+=30*z
    d.dot(x,y+23*z,25*z,'D3D7D6',f,13*z)
    d.box(x,y+56*z,88*z,73*z,'B45924',f,16*z)
    d.box(x,y+51*z,88*z,68*z,SUN,f,16*z)
    d.l(x-32*z,y+25*z,x+28*z,y+25*z,'FFF2BB',6*z,f)
    d.dot(x,y+47*z,10*z,DARK,f)
    d.l(x,y+50*z,x,y+67*z,DARK,9*z,f)

def gauge(d,p,q,c,alpha,limit):
    if alpha<=0:return
    x,y=lerp(p,q,alpha)
    a,b=p
    length=hypot(x-a,y-b)
    d.l(a,b,x,y,DARK,23)
    d.l(a,b,x,y,c,16)
    theta=atan2(y-b,x-a)
    for i in range(1,int(length/30)):
        px,py=lerp((a,b),(x,y),i*30/length)
        h=9 if i%4==0 else 5
        d.l(px,py,px-h*sin(theta),py+h*cos(theta),DARK,4)
    if length>=limit:
        d.dot(*lerp(p,(x,y),limit/length),13,W)
    d.ball(x,y,15,c)

def gate(d,g,x,y,z=1,kind=''):
    k,t=d.k,d.t
    span=610*z
    high=423*z
    drop=171*z
    ground=y+high+drop+28*z
    sag=0
    lock=1
    fit=1
    rope=rigid=bad=arrow=0
    title=''
    col=W
    if k==1:
        fit=sm(t,0,2.44)
        lock=g('treo một cái',.8)
        sag=g('Buông tay',.64)
    if k==2:
        sag=1-g('nhấc đầu',1.03)+g('hạ xuống',.84)-g('chốt ở góc',1.8)+g('hình bình hành',1.21)
        title='Cạnh giữ nguyên · góc thay đổi'
    if k==3:
        sag=g('Hạ cổng',1.43)
    if k==4:
        bad=g('buộc từ chân',1.98)
        sag=1-g('Chỉnh cổng',1.36)+g('Thả tay',.82)
        title='Hai đầu lại gần' if sag>.93 else 'Dây vừa căng'
        col=SEA if sag>.93 else SUN
    if k==5:
        lock=g('treo lại',1)
        rope=g('Móc đầu',2.11)
        arrow=g('Dây căng',.67)
        title='Dây chịu kéo'
        col=SUN
    if k==6:
        rope=1
        solo=g('thử cầm',1)
        lock=1-solo
        title='Tam giác giữ nguyên hình'
    if k==7:
        rope=1-g('tháo dây',.68)
        rigid=g('một thanh cứng',1.7)
        arrow=g('chịu nén',.7)
        title='Thanh chịu nén'
        col=SEA
    if k==8:
        rope=1 if kind=='dây' else 0
        rigid=1-rope
        arrow=g('hai đường chéo',.75)*(1-g('thả cổng',.56))
    # Both horizontal links have the same length and rotate by the same angle.
    dy=sag*drop
    dx=sqrt(span*span-dy*dy)
    t0=(x,y)
    t1=(x+dx,y+dy)
    b0=(x,y+high)
    b1=(x+dx,y+dy+high)
    L=hypot(span,high)
    tail=1-solo if k==6 else 1
    if k!=8:
        d.glow(499,1029,764,320,REF,.13*tail)
        for j in range(27):
            xx=88+(j*197)%851
            yy=ground-16-21*(j%4)
            d.l(xx,ground,xx+9*sin(j),yy,'7EB79C',5,tail*.26)
    d.l(x-134*z,ground,x+span+112*z,ground,'658C7D',15*z,tail)
    d.l(x-108*z,ground+4*z,x+span+112*z,ground+4*z,'94CDB4',6*z,tail)
    d.box(x-68*z,(y-85*z+ground)*.5,102*z,ground-y+85*z,'654336',tail,9*z)
    d.box(x-78*z,(y-85*z+ground)*.5,77*z,ground-y+84*z,'92614C',tail,8*z)
    d.l(x-97*z,y-70*z,x-97*z,ground-11*z,'E0935C',7*z,.45*tail)
    for point in (t0,b0):
        xx,yy=point
        d.l(xx-79*z,yy,xx,yy,'5D7381',33*z,tail)
        d.l(xx-88*z,yy-9*z,xx-7*z,yy-9*z,'C0D1CC',8*z,tail)
        pin(d,(xx-74*z,yy),.64*z,tail)
    if k==1:
        d.glow(*b1,85,70,RED,.42*sag)
    if k in (2,3,4):
        d.l(*t0,x+span,y,REF,6,sag*.47)
        d.l(*b0,x+span,y+high,REF,6,sag*.47)
    if k==5:
        d.l(*b0,x+sqrt(span**2-drop**2),y+high+drop,RED,6,.48)
        if arrow:
            d.arrow(*lerp(b1,(b1[0],ground),.21),*lerp(b1,(b1[0],ground),.89),G,8,arrow)
            d.arrow(*lerp(b1,(b1[0],ground),.89),*lerp(b1,(b1[0],ground),.21),G,8,arrow)
    if k==6:
        d.poly([t0,t1,b1],SEA,.38*tail)
        d.poly([t0,b0,b1],SUN,.32)
        d.tag('1',x+185,y+283,61,W,tail)
        d.tag('2',x+413,y+148,61,W,tail)
    if k==8:
        d.box(x+span+110*z,(y+ground)*.5,61*z,ground-y,'7E5240',1,8*z)
        latch=g('đều cài',.8)
        d.l(x+span+(114-75*latch)*z,y+high*.56,x+span+114*z,y+high*.56,M,23*z)
        d.glow(x+span+44*z,y+high*.56,59*z,59*z,G,.56*latch)
    links=[(t0,b0,1),(t0,t1,tail),(t1,b1,tail),(b0,b1,1)]
    for i,(left,right,a) in enumerate(links):
        m=sm(fit*4,i,i+1)
        if m:bar(d,left,lerp(left,right,m),z,a)
    if k==1:
        q=g('đo lại',3.85)
        for i,(left,right,_) in enumerate(links):
            w=sm(q*4,i,i+.9)
            if w:gauge(d,left,right,SUN,w,920)
    if k==2:
        theta=atan2(dy,dx)
        for center,start,end in [(t0,theta,pi/2),(b0,-pi/2,theta)]:
            path=[(center[0]+94*cos(mix(start,end,j/24)),center[1]+94*sin(mix(start,end,j/24))) for j in range(25)]
            d.path(path,SUN,8,g('cái chốt',.61))
        for p in (t0,t1,b0,b1):d.dot(*p,37,SEA,g('cái chốt',.6),6)
    if k==3:
        v=g('một đầu thước',2.55)
        h=g('Còn đường',1.68)
        gauge(d,t0,b1,SUN,v,L)
        gauge(d,b0,t1,SEA,h,L)
        d.tag('Dài thêm',343,1421,44,SUN,sag)
        d.tag('Ngắn lại',690,1421,44,SEA,h)
        for xx,w,c,length in [(342,sag,SUN,hypot(dx,high+dy)),(690,h,SEA,hypot(dx,high-dy))]:
            delta=237*(length/L-1)
            d.l(xx-125,1482,xx+112,1482,REF,12,.62*w)
            d.l(xx-125,1482,xx+112+delta,1482,c,12,w)
            d.l(xx+112,1464,xx+112,1500,W,5,w)
    if bad:
        cable(d,b0,t1,z,L,bad)
        closer=g('hai đầu vừa',.7)
        for i,j in [(.11,.31),(.89,.69)]:
            d.arrow(*lerp(b0,t1,i),*lerp(b0,t1,j),SEA,8,closer)
    if rope:cable(d,t0,b1,z,L,rope)
    if k==6:
        bar(d,t0,b1,z,solo,'BF882E')
        hi=g('Muốn đổi góc',.75)-g('que thứ ba',.64)
        if hi>0:
            q=(x+sqrt(span**2-drop**2),y+high+drop)
            d.l(*b0,*q,RED,14,hi*.85)
            d.l(*t0,*q,RED,7,hi*.85)
            d.arrow(*lerp(t0,q,.866),*q,W,9,hi)
            d.tag('Phải dài thêm',501,1366,42,RED,hi)
        d.arrow(x+span,y+high-191,x+span,y+high-52,SUN,10,solo)
    if rigid:bar(d,b0,lerp(b0,t1,rigid),z,1,'4FADBF')
    if arrow:
        for i,j in [(.11,.37),(.89,.63)]:
            if rope:d.arrow(*lerp(t0,b1,i),*lerp(t0,b1,j),W,10*z,arrow)
            else:d.arrow(*lerp(b0,t1,j),*lerp(b0,t1,i),W,10*z,arrow)
    for i,p in enumerate((t0,b0,t1,b1)):
        pin(d,p,z,sm(4*fit,i,i+.8)*(tail if i==2 else 1),-.73+dy/span)
    padlock(d,b1[0]+21*z,b1[1]-185*z,z,lock)
    if title:
        show={1:fit,2:g('Bốn cạnh',.6),4:bad,5:rope,6:1,7:rigid}.get(k,1)
        d.tag(title,501,1437 if k!=6 else 1463,47,col,show)

def draw(d):
    t,k=d.t,d.k
    def g(word,w=.85,delay=0):
        b=d.when(word)
        b=d.end/2 if b is None else b
        return sm(t,b+delay,b+delay+w)
    if k==7 and g("Mình tháo",.21)<.5:
        im=picture(d.root/'assets/gate.jpg')
        blit(d.img,im,509,961,1,831/im.width)
        d.tag('Mick Garratt · CC BY-SA 2.0',510,1438,30,M)
        return
    if k==8:
        gate(d,g,207,626,.63,'dây')
        gate(d,g,207,1098,.63,'thanh')
        q=g("thả cổng",1.5)
        for yy,name,subtitle,c,sign in [(775,"Dây kéo","Bị kéo xa",SUN,1),(1247,"Thanh chống","Bị ép gần",SEA,-1)]:
            xx=804
            d.tag(name,xx,yy-52*q,37,c,limit=218)
            d.tag(subtitle,xx,yy+22,35,W,q)
            for j in [-1,1]:
                i=xx+63*j
                d.l(i,yy+64,i,yy+100,REF,4,q)
                d.arrow(xx+j*(55-37*sign*q),yy+82,xx+j*(55+37*sign*q),yy+82,c,7,q)
        return
    gate(d,g,218,693,1)
