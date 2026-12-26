"""Sợi mì, kẹp ray trượt và diễn biến sóng uốn sau vết nứt."""
from math import cos,sin,pi,exp,atan2
from core.minh_hoa import sm,mix,along,W,C,R,A
THEME=('FFB979','24191C')
ACCENTS={1:['hai mảnh'],2:['hai cái kẹp'],3:['nứt ngang'],4:['thả tự do'],5:['sóng uốn'],6:['mẩu ngắn'],7:['xoắn'],8:['vết gãy']}
SFX=[dict(khung=k,t=t,am='tick',muc=-20 if k==8 else -25,ly_do=s) for k,t,s in [
(1,4.88,'Bẻ cong tới lúc gãy'),(3,10.04,'Tách hai đầu tự do'),(5,13.12,'Vết nứt tiếp theo'),(7,5.12,'Nhả xoắn khi tách'),(8,10.07,'Nghe lại thời điểm gãy ban đầu')]]
GOLD='EDB255'; TOP='FFE6A0'; EDGE='714024'; TEAL='68E9D9'; PINK='FD725E'
def tray(d,x=535,y=1020,w=906,h=670):
    d.glow(x,y+20,w*.7,h*.68,'110D0E',.9)
    d.box(x,y,w,h,'744C3B',1,50)
    d.box(x,y-6,w-4,h-6,'A67954',1,48)
    d.box(x,y-8,w-12,h-12,'4C3D37',1,47)
    d.box(x,y,w-38,h-34,'1A171D',1,37)
    d.box(x,y+14,w-51,h-65,'242329',1,31)
    d.l(x-w/2+51,y-h/2+9,x+w/2-49,y-h/2+9,'DFB882',3,.68)
    for i in range(64):
        d.dot(x-w*.42+w*.84*(i*.617%1),y-.4*h+.8*h*(i*i*.1432%1),i%2+1,'DBC7B1',.1)
    for side in [-1,1]:
        d.box(x+side*(w*.5-40),y,16,126,'120F14',1,7)
def clamp(d,x,y,dir,a=1,theta=0):
    # parallel-jaw carriage connected to a threaded adjustment barrel
    d.box(x-dir*5,y+45,107,67,'212532',a,8)
    d.l(x-dir*49,y+40,x+dir*33,y+40,'5C6671',9,a)
    d.box(x-dir*26,y,64,124,'455565',a,10)
    for j in range(4):
        d.l(x-dir*(49-j*12),y-51,x-dir*(49-j*12),y+51,'A5B6BE',4,a*.83)
    d.box(x+dir*6,y,51,80,'8A9CAD',a,9)
    for j in (-1,1):
        d.box(x+dir*20,y+19*j,54,26,'BA9B7B',a,5)
        d.l(x-dir*1,y+17*j,x+dir*38,y+17*j,'F5D8B4',4,a)
    d.ball(x-dir*22,y,23,'6C8390',a)
    d.l(x-dir*22-14*cos(theta),y-14*sin(theta),x-dir*22+14*cos(theta),y+14*sin(theta),'171E30',6,a)
def rail(d,y):
    d.box(540,y+73,827,35,'495361',1,10)
    d.l(136,y+60,945,y+60,'9AA6AB',4)
    for j in range(29):
        x=165+j*27
        d.l(x,y+73,x,y+80-(j%5==0)*6,'D0D0C6',2,.65)
def pasta(d,pts,w=16,a=1,main=GOLD):
    if len(pts)<2:return
    d.path([(x,y+5) for x,y in pts],EDGE,w+3,a*.8)
    d.path(pts,main,w,a)
    d.path([(x-1,y-.22*w) for x,y in pts],TOP,w*.22,a*.92)
def crack(d,x,y,g):
    k=sm(g,.0,.31)*(1-sm(g,.5,1.04))
    d.glow(x,y,100,83,'FF9F58',k*.78)
    for i in range(8):
        a=pi*.25*i+.18
        d.l(x+(24+g*39)*cos(a),y+(24+g*39)*sin(a),x+(44+g*64)*cos(a),y+(44+g*64)*sin(a),TOP,5,k)
def bend(q,z,x=540,y=1090,L=336):
    # Arc length stays at 2 L while two jaws converge.
    a=.00001+1.29*z
    return x+L*sin(q*a)/a, y-L*(cos(q*a)-cos(a))/a
def rig(d,z,y=1090,turn=0,amount=1):
    p=[bend(j/18,z,y=y) for j in range(-18,19)]
    rail(d,y)
    for i in [-1,1]:
        x=p[0 if i<0 else -1][0]
        clamp(d,x,y,-i,amount,i*turn)
    return p
def pieces(d,x,y,f,num=3,alpha=1):
    # Keep the short central fragment in the total length.
    lengths=(301,111,300) if num==3 else (356,356)
    x0=x-356
    for j,h in enumerate(lengths):
        c=x0+.5*h; x0+=h
        s=-1 if j==0 else 1
        yy=y+f*([34,149,20][j] if num==3 else 18*s)
        a=f*([-.27,.9,.21][j] if num==3 else s*.19)
        jx=c+(0 if j==1 and num==3 else s*28*f)
        pasta(d,[(jx+s0*(h*.5-6)*cos(a),yy+s0*(h*.5-6)*sin(a)) for s0 in [-1,1]],21,alpha)
        if j==1 and num==3:
            returnpos=(jx,yy)
    if num==3:return returnpos
def first(d):
    t=d.t;z=sm(t,.75,4.65);b=sm(t,4.74,5.64)
    tray(d)
    if b<1:
        pts=[bend(i/22,z) for i in range(-22,23)]
        pasta(d,pts,a=1-b)
        for j in (-1,1):
            x,y=bend(j,z)
            # Two fingers pinch opposite ends before release.
            d.l(x+j*78,y+59,x+6*j,y+8,'BE7754',49,1-b)
            d.l(x+j*82,y+4,x+8*j,y-14,'EDAC7F',46,1-b)
            d.l(x+j*29,y-17,x+j*11,y-17,'FFD4AA',19,1-b)
            d.l(x+j*45,y+52,x+j*23,y+31,'F5A674',13,1-b)
    if b>.001:
        # Brief ballistic fall onto a matte tray
        c=sm(t,4.77,5.71)
        px,py=pieces(d,540,918+c*66,c,alpha=sm(t,4.76,5.2))
        d.dot(px,py,82+6*sin(t*4),PINK,sm(t,11.4,12.7),5)
        d.arrow(685,1250,596,1178,PINK,6,sm(t,12,13.7))
    if 4.74<t<5.78:crack(d,540,916,t-4.74)
def second(d):
    t=d.t;tray(d)
    z=sm(t,5.3,14.56)
    p=rig(d,z,1100,amount=sm(t,.9,3.6))
    gap=sm(t,15.1,15.68)*22
    for j in (-1,1):
        part=[(x+j*gap*(1-abs(i-18)/18),y) for i,(x,y) in enumerate(p) if (j<0 and i<=18) or (j>0 and i>=18)]
        pasta(d,part,18)
    x,y=bend(-.25,z,y=1100)
    d.l(x-5,y-18,x+5,y+17,PINK,8)
    if t>7:
        a=sm(t,7,9)
        d.box(540,1005,806,485,'80BED8',a*.08,26)
        d.l(183,792,907,792,'D3E9EF',3,.61*a)
        d.l(234,795,183,868,'B2CCC7',8,.31*a)
        d.l(270,795,183,920,'B2CCC7',6,.24*a)
    if 15.1<t<16.12:crack(d,540,p[18][1],t-15.1)
def closeup(d):
    t=d.t
    b=sm(t,0,5); gap=sm(t,10.05,11.4)
    def surface(u,side):
        # Thick highlighted section; compare equal-angular marks on both edges
        a=u*(.07+b*.97); rad=408/(.07+b*.97)+side*53
        return 540+rad*sin(a)+28*gap*(1 if u>=0 else -1),1105-410*(cos(a)-cos(.07+b*.97))/(.07+b*.97)-side*53*cos(a)
    for j in (-1,1):
        p=[[surface(j*(i/20+.000001),side) for i in range(21)] for side in (-1,1)]
        for i in range(20):
            d.poly([p[0][i],p[1][i],p[1][i+1],p[0][i+1]],GOLD)
        d.path(p[1],TOP,6)
        d.path(p[0],EDGE,7)
        for i in range(1,21,2):d.l(*p[0][i],*p[1][i],'A66439',3,.76)
        d.arrow(*surface(j*.23,1.72),*surface(j*.85,1.72),PINK,7,sm(t,2,3.45)*(1-sm(t,9.8,10.5)))
        d.arrow(*surface(j*.84,-1.47),*surface(j*.25,-1.47),TEAL,7,sm(t,4.15,5.78)*(1-sm(t,9.8,10.5)))
    d.tag('Mặt ngoài',540,644,37,PINK,sm(t,2,3.3))
    d.tag('Mặt trong',540,1210,37,TEAL,sm(t,4.4,5.8))
    if 9.7<t<11.1:crack(d,540,912,t-9.7)
    if gap>0:
        for i in [-1,1]:d.dot(540+28*gap*i,913,9,PINK,gap)
def wave(d):
    t=d.t;k=d.k
    F=sm(t,8.65,15.5) if k==4 else .45+.55*sm(t,1.5,11.35)
    y=1150
    # Integrate local tangent from the clamped base to free end, ensuring
    # length preservation. The unloading front travels back toward the base.
    x=171;pts=[(x,y)]
    m=50;front=1.02-.42*F
    for j in range(1,m+1):
        u=j/m
        angle=-.91+.90*u
        release=sm(u,front-.108,front+.06)
        pulse=.38*exp(-(((u-front)/.087)**2))
        angle+=(-.83-.90*u+.91)*release*F+.40*pulse*F
        if k==4 and t<6:angle+=0
        x+=15.4*cos(angle)
        y+=15.4*sin(angle)
        pts.append((x,y))
    g=sm(t,6.55,7.48) if k==4 else 1
    baseline=[(171,1150)]
    for j in range(1,m+1):
        ang=-.91+.90*j/m; xx,yy=baseline[-1]
        baseline.append((xx+15.4*cos(ang),yy+15.4*sin(ang)))
    d.path(baseline,'B4B8BF',5,.36)
    clamp(d,153,1165,1)
    if k==4:
        d.l(*baseline[-1],979,baseline[-1][1]+14,GOLD,20,1-g)
        pasta(d,pts,22)
        d.dot(*pts[-1],14,PINK,g)
        d.dot(*pts[-1],37+3*sin(t*4),PINK,g,3)
        d.tag('Đầu tự do',784,585,35,PINK,g)
    else:
        ix=31
        gap=sm(t,12.35,13.36)
        pasta(d,pts[:ix+1],22)
        lifted=[(xx+18*gap,yy+442*gap*gap) for xx,yy in pts[ix:]]
        pasta(d,lifted,22)
        if 12.35<t<13.4:crack(d,*pts[ix],t-12.35)
        d.dot(*lifted[-1],13,PINK)
        d.dot(*pts[ix],12,TEAL,sm(t,9.86,12.15))
        x,y=along(pts,min(1,front))
        d.dot(x,y,62+5*sin(t*3),TEAL,.73*(1-gap),4)
        d.arrow(780,1246,372,1246,TEAL,7,(1-gap),sm(t,.1,8.3))
        d.tag('Sóng uốn',578,1304,33,TEAL,(1-gap)*sm(t,3,7))
    p=pts[32] if k==4 else lifted[1]
    d.l(p[0]-5,p[1]-20,p[0]+5,p[1]+20,'C06E51',7)
    d.l(145,1212,145,1275,'CBD3D8',18)
    d.l(94,1279,189,1279,'70869B',16)
def replay(d):
    tray(d); t=d.t
    if d.k==6:
        f=1-sm(t,1.7,4.69)+sm(t,5.5,6.52)
        x,y=pieces(d,540,945,f)
        d.dot(x,y,85+4*sin(t*3),PINK,1-sm(t,7,10),5)
        for j in [-1,1]:
            d.arrow(540+150*j,818,540+57*j,913,A,6,(1-f))
        d.l(177,1075,903,1075,'FFD79F',4,.61*(1-f))
        d.tag('A',421,791,34,A,(1-f))
        d.tag('B',660,791,34,A,(1-f))
        d.tag('Làm sao tránh lần gãy tiếp?',538,1261,38,TEAL,sm(t,8.8,10.7))
    else:
        pasta(d,[(178,831),(898,831)],25,.22)
        pieces(d,540,831,1-sm(t,.14,3.1),2)
        d.dot(541,830,33,TEAL,sm(t,2,3.5),3)
        d.tag('Xoắn rồi uốn',540,748,33,TEAL)
        d.l(182,973,895,973,'B5BABF',2,.6)
        if t>7.5:
            a=sm(t,7.5,8.93)
            x,y=pieces(d,540,1076,sm(t,10.02,10.57),3)
            d.tag('Chỉ uốn',540,1028,32,A,a)
            d.dot(x,y,77+6*sin(t*3),PINK,sm(t,10.2,12.32),4)
            if 10.02<t<11.05:crack(d,540,1076,t-10.02)
def twist(d):
    t=d.t
    a=sm(t,.12,2.98);b=sm(t,5.03,7.78)
    z=sm(t,2.5,4.93)*(1-b*.9)
    turn=a*pi*(1-b)
    p=rig(d,z,1099,turn)
    for j in (-1,1):
        arc=[(x+j*30*b*(1-abs(i-18)/18),y) for i,(x,y) in enumerate(p) if (j<0 and i<=18) or (j>0 and i>=18)]
        pasta(d,arc,33)
        d.path([(x,y+13*sin(turn*j*3*(i/18))) for i,(x,y) in enumerate(arc)],'915232',6)
    if 4.94<t<5.98:crack(d,540,p[18][1],t-4.94)
    for j in (-1,1):
        x=540+240*j
        arc=[(x+100*cos(-pi*.6+1.48*pi*i/24),765+j*70*sin(-pi*.6+1.48*pi*i/24)) for i in range(25)]
        d.path(arc,C,6,(1-b)*a)
        d.arrow(*arc[-7],*arc[-1],C,7,(1-b)*a)
    d.tag('Xoắn quanh trục',540,623,38,TEAL,a*(1-b))
    d.tag('Sau khi nhả xoắn',540,737,36,TEAL,b)
    for j in (-1,1):
        q=sm(t,8.3,13.4)
        d.arrow(540+250*j,897,540+125*j,990,A,6,b*q)
        d.dot(540+30*j,p[18][1],24+(t*1.3%1)*30,TEAL,(1-t*1.3%1)*b*q*.83,3)
    d.tag('Hai mảnh',540,1324,40,TOP,b*sm(t,12.3,14.6))
def draw(d):
    if d.k==1:first(d)
    elif d.k==2:second(d)
    elif d.k==3:closeup(d)
    elif d.k in (4,5):wave(d)
    elif d.k==7:twist(d)
    else:replay(d)
