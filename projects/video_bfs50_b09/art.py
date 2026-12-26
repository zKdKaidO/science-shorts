"""Ống đàn hồi trong tiết diện dọc. Cùng một đường ống cho thử tay và đầu bơm."""
from core.minh_hoa import *

THEME=('38DBE1','0A1B2A')
INK='FFCF78'
ROSE='FF917B'
BLUE='10A8FB'
WATER='26CEF9'
PALE='A6F7FF'
TUBE='B8E5D5'
WHITE='F5FCFA'
DARK='05131F'
TIN='718E9B'
COPPER='DA8249'
GOLD='FFCF70'
X,Y,R=506,941,242
AX=189
ROLLER=65
PERIOD=2*pi/3
ACCENTS={1:['khăn vẫn phải sạch'],2:['xẹp kín'],4:['lùi lại'],6:['hai bánh'],7:['quá nhanh'],8:['bơm nhu động']}
SFX=[dict(khung=k,t=t,am='tick',muc=-31,ly_do=s) for k,t,s in [
    (5,6.83,'Trục khớp vào đế'),(5,10.16,'Chốt bánh lăn vào tay quay'),
    (6,7.52,'Gắn bánh thứ hai'),(6,8.22,'Gắn bánh thứ ba')]]


def xy(x,y,r,z):
    return x+r*cos(z),y+r*sin(z)


def roller(d,x,y,r,angle,a=1):
    if a<=.01:return
    for z,c in [(1,DARK),(.953,'B66340'),(.875,GOLD),(.69,'DA783C'),(.57,'803C32'),(.47,DARK)]:
        d.dot(x,y,r*z,c,a)
    for i in range(5):
        z=angle+i*pi*.4
        d.l(*xy(x,y,.51*r,z),*xy(x,y,.75*r,z),'F5AC55',.13*r,a)
    d.ball(x,y,r*.31,'D7ECEE',a)
    d.l(*xy(x,y,.22*r,angle),*xy(x,y,-.22*r,angle),DARK,max(2,.09*r),a)


def paper(d,x,y,a=1,scale=1):
    if a<=.01:return
    def p(i,j):
        return x+scale*i,y+scale*j
    d.poly([p(-74,-62),p(80,-80),p(99,66),p(-63,84)],'CCD8D8',a)
    d.poly([p(-93,-81),p(90,-70),p(79,79),p(-105,67)],WHITE,a)
    d.poly([p(90,-70),p(79,79),p(24,76)],'DEEBEE',a)
    for i in range(8):
        d.dot(*p(-80+i*16,55+i),2.7,'8CABB7',a)


def glass(d,x,y,depth,flow):
    """Bottom y. Exterior at x ±103. Tube at the back of the two rims."""
    d.box(x,y+13,229,25,DARK,r=11)
    d.poly([(x-104,y-207),(x+104,y-207),(x+87,y),(x-87,y)],'99C8DE',.20)
    h=max(0,depth)
    if h:
        top=y-10-h
        waves=[(x-79-h*.076+(158+h*.152)*i/24,top+3*sin(i*.6+3*d.t)*flow) for i in range(25)]
        d.poly(waves+[(x+79,y-10),(x-79,y-10)],BLUE,.91)
        d.path(waves,PALE,6)
        d.l(x-64,top+12,x+64,top+12,WATER,5,.76)
    d.path([(x-104,y-206),(x-88,y-9),(x-78,y),(x+78,y),(x+88,y-9),(x+104,y-206)],'CAEFF9',9,.83)
    for sign in (-1,1):
        d.l(x+sign*106,y-207,x+sign*92,y-207,W,9)
    d.l(x-84,y-182,x-73,y-64,W,.0+9,.66)
    for j in range(4):
        d.l(x+56,y-52-j*39,x+72,y-52-j*39,W,4,.65)
    return y-10-h


def drop(d,x,top,bottom,f,r=14,a=1):
    if f<=0 or a<.01:return
    if f<.80:
        p=f/.80
        y=mix(top,bottom,p*p)
        rr=r*min(1,4*f+.2)
        d.poly([(x-rr,y),(x,y-rr*(1+1.4*p)),(x+rr,y)],WATER,a)
        d.ball(x,y,rr,WATER,a)
        d.dot(x-rr*.33,y-rr*.3,rr*.22,WHITE,a)
    elif f<1:
        s=(f-.8)*5
        d.orbit(x,bottom,7+44*s,3+4*s,PALE,a*(1-s),4)
        for h in (-1,1):
            d.dot(x+h*(13+18*s),bottom-18*sin(pi*s),5,PALE,a*(1-s))


def finger(d,x,side,pressure,a=1,alt=False):
    if a<=.01:return
    y=865
    col='FFC6A3' if not alt else 'E7A382'
    ink='AE5B44' if not alt else '8C493F'
    tip=y+side*(66+31*(1-pressure))
    lean=side*46
    tail=(x+lean,tip+side*125)
    for c,w in [(ink,119),(col,108)]:
        d.l(x,tip,*tail,c,w,a)
    d.l(x-side*34,tip+side*10,x+lean-side*34,tail[1],WHITE,8,.33*a)
    # Crease and nail follow the finger axis.
    d.l(x+lean-44,tail[1]-side*39,x+lean+12,tail[1]-side*57,ink,5,.51*a)
    d.l(x+lean-33,tail[1]-side*32,x+lean+11,tail[1]-side*46,ink,3,.35*a)
    if side<0:
        d.l(x,tip-3,x-11,tip-36,'C17461',63,a)
        d.l(x,tip-3,x-11,tip-36,'FFDAD1',56,a)
        d.l(x-13,tip-9,x-19,tip-28,WHITE,8,.75*a)
    else:
        d.path([(x-23,tip-23),(x,tip-30),(x+20,tip-23)],ink,3,.4*a)


def strip(d,pts,widths,c,a):
    """Smooth elastic envelope. Each sample is a local half-width in project pixels."""
    if a<=.01:return
    for j in range(len(pts)-1):
        w=min(widths[j],widths[j+1])
        if w>.84:d.l(*pts[j],*pts[j+1],c,w*2,a)


def bez(p,a,b,q,u):
    v=1-u
    return tuple(o*v**3+3*g*u*v*v+3*k*v*u*u+m*u**3 for o,g,k,m in zip(p,a,b,q))


def tubing(d,bend,hands,wheels,flow,*,a=1,air=0,fast=0,lift=0,pressure=0,halo=0,extension=1):
    if a<.01:return
    p=[]; wid=[]; fill=[]; shine=[]; bright=[]; loc=[]
    def point(x,y,h=23,dx=0,dy=-1,v=1,lit=False,ang=0):
        p.append((x,y-lift))
        wid.append(h+10)
        fill.append(h*v)
        shine.append((x+.64*h*dx,y-lift+.64*h*dy))
        bright.append(lit)
        loc.append(ang)
    x0=X-R
    # From submerged intake to left edge of the work surface.
    left=(x0,mix(865,Y,bend))
    for i in range(34):
        u=i/34
        x,y=bez((162,1344),(162,1020),(mix(162,x0,bend),mix(865,1060,bend)),left,u)
        point(x,y,23,-1,0)
    for i in range(91):
        q=i/90
        z=pi+q*pi
        x=mix(x0+2*R*q,X+R*cos(z),bend)
        y=mix(865,Y+R*sin(z),bend)
        dx,dy=bend*cos(z),mix(-1,sin(z),bend)
        squeezed=0
        for xx,power,_ in hands:
            squeezed=max(squeezed,power*(1-sm(abs(x-xx),16,72)))
        under=0
        heat=False
        for _,alpha,act in wheels:
            diff=atan2(sin(z-alpha),cos(z-alpha))
            # Tangent roller profile against the housing's cylindrical inside surface.
            offset=AX*sin(diff)
            if abs(offset)<ROLLER and abs(diff)<pi/2:
                edge=AX*cos(diff)+sqrt(ROLLER**2-offset**2)
                squeezed=max(squeezed,act*min(1,max(0,(edge-(R-33))/45)))
            if 0<diff<PERIOD:
                under=max(under,.74*fast*(1-sm(diff,.05,PERIOD)))
        if wheels and halo:
            hits=sorted(a%(2*pi) for _,a,w in wheels if pi-.01<=a%(2*pi)<=2*pi and w>.97)
            heat=len(hits)>1 and hits[0]<z<hits[-1]
        if hands and pressure:
            # Recently released area slowly fills out before the next stroke.
            xx=hands[0][0]
            under=max(under,pressure*(1-sm(abs(x-(xx-90)),.5,85))*.74)
        cut=.61*(1-extension)
        support=sm(min(z-pi,2*pi-z),cut-.16,cut) if wheels else 1
        h=23*(1-max(squeezed*support,under))
        delta=(23-h+46*squeezed*(1-support))*bend
        point(x+dx*delta,y+dy*delta,h,dx,dy,lit=heat,ang=z)
    right=(X+R,mix(865,Y,bend))
    for i in range(1,24):
        q=i/23
        x,y=bez(right,(mix(845,X+R,bend),mix(865,1022,bend)),(858,947),(858,1006),q)
        point(x,y,23,1,0,1-sm(q,1.025-air,1.045-air))
    strip(d,p,[w+4 for w in wid],DARK,a)
    strip(d,p,wid,TUBE,a)
    strip(d,p,[w-4 for w in wid],WHITE,a)
    strip(d,p,fill,BLUE,a)
    strip(d,p,[w*.73 for w in fill],WATER,a)
    if halo:
        strip(d,p,[h*.65 if hit else 0 for h,hit in zip(fill,bright)],PALE,a*halo)
    strip(d,shine,[min(h*.18,3) for h in fill],WHITE,a*.75)
    # Open sections, including the submerged tip. The meniscus retreats on release.
    for x,y,wet in [(162,1344,True),(858,1006,air<.04)]:
        y-=lift
        d.rect(x,y+17,66,34,TUBE,a)
        d.rect(x,y+17,46,34,WATER if wet else WHITE,a)
        d.l(x-32,y+34,x+32,y+34,WHITE,11,a)
        d.l(x-20,y+34,x+20,y+34,BLUE if wet else TIN,11,a)
    # Small tracking spots follow water, vanish at a fully closed section.
    for j in range(15):
        idx=(j/15+flow)%1*(len(p)-1)
        i=int(idx)
        if fill[i]<10 or fill[i+1]<10:continue
        x,y=along(p,idx/(len(p)-1))
        d.dot(x,y,5,PALE,a*.88)


def guide(d,x,y,r,alpha,a,span):
    if a<.01:return
    pts=[xy(x,y,r,alpha+span*i/27) for i in range(28)]
    d.path(pts,GOLD,7,a)
    b=alpha+span+pi/2
    for sign in (-1,1):
        d.l(*pts[-1],*xy(*pts[-1],-27,b+.59*sign),GOLD,7,a)


def drive(d,ax,arms,wheels,off=0):
    if ax<.01:return
    d.dot(X,Y,99,'061926',ax)
    d.dot(X,Y,92,'235269',ax)
    for part,ang,a in arms:
        x,y=xy(X,Y,AX*part,ang)
        d.l(X,Y+5,x,y+5,DARK,68,a)
        d.l(X,Y,x,y,'5F8496',62,a)
        d.l(X,Y-6,x,y-6,'ABCED2',46,a)
        d.l(X,Y,x,y,'548290',21,a)
        d.dot(x,y,24,DARK,a)
    d.dot(X,Y,62,DARK,ax)
    d.dot(X,Y,53,'F4C780',ax)
    d.dot(X,Y,41,'896044',ax)
    d.ball(X,Y,29,'B7E6F2',ax)
    for i,ang,a in wheels:
        x,y=xy(X,Y,AX,ang)
        roller(d,x,y,ROLLER,-ang*AX/ROLLER,a)


def race(d,strength,extension):
    if strength<.01:return
    start=pi+(1-extension)*.61
    stop=2*pi-(1-extension)*.61
    pts=[xy(X,Y,R+51,mix(start,stop,j/54)) for j in range(55)]
    d.path(pts,DARK,54,strength)
    d.path(pts,'60899A',40,strength)
    d.path(pts,'C0DFE2',17,strength)
    for ix in range(0,55,9):
        x,y=pts[ix]
        d.dot(x,y,11,'29495F',strength)
        d.ball(x,y,7,'DFE7ED',strength)


def draw(d):
    k,t=d.k,d.t
    def rise(word,when,width=.59,shift=0):
        start=d.when(word)
        start=(when if start is None else start)+shift
        return sm(t,start,start+width)
    if k<=4:
        by_hand(d,rise)
    else:
        pump(d,rise)


def by_hand(d,rise):
    k,t=d.k,d.t
    squeeze=0
    hand=1
    alt=0
    pinch=1
    x=506
    back=0
    flow=0
    second=300
    second_p=1
    recovery=0
    if k==1:
        hand=rise('Mình thử',10,.81)
        squeeze=rise('ống mềm',11.85,1.26)
        pinch=squeeze
        flow=.028*squeeze
    if k==2:
        squeeze=rise('xẹp kín',5.6,.69)
        x=485-110*rise('thử giữ',3.35,1.07)+314*rise('vuốt dần',6.5,8.1)
        pinch=.68+.32*squeeze
        flow=.25*rise('vuốt dần',6.5,8.15)
    if k==3:
        x=400+168*sm(t,1.1,4.2)+110*rise('một lần',13.1,3.3)
        flow=.1*sm(t,1.1,4.2)+.12*sm(t,8.2,13.3)+.11*sm(t,13.3,16.6)
        recovery=sm(t,1.5,3.35)*(1-sm(t,3.5,4.68))
    if k==4:
        release=rise('nhấc tay',.2,1.13)
        pinch=1-release+rise('ngón thứ hai',6.2,.72)-rise('ngón đầu nhả',8.13,.54)
        hand=1-release+rise('ngón thứ hai',6.2,.72)-rise('ngón đầu nhả',8.13,.54)
        x=686
        alt=rise('phải kẹp',6.99,.57)
        back=.77*rise('cột nước',3.4,2.26)*(1-rise('đổi tay',9.62,1.45))
        flow=-.13*back
        if t>=8.83:
            f=sm(t,8.83,10.74)+sm(t,10.86,12.56)+sm(t,12.71,14.63)
            flow+=.22*f
            second=310+370*(min(1,f) if f<1.7 else max(0,f-2))
            x=310+370*min(1,max(0,f-1))
            hand=sm(f,.68,.91)*(1-sm(f,1.97,2.21))
            pinch=hand
            alt=1-sm(f,.98,1.24)+sm(f,1.66,1.94)
    left=glass(d,162,1403,{1:150,2:149,3:143,4:136}[k]-9*flow,1)
    right=glass(d,858,1270,{1:0,2:12*rise('rơi ra',16),3:13,4:24+18*sm(t,10,14)}[k],1)
    hands=[(x,pinch*hand,0),(second,second_p*alt,1)]
    tubing(d,0,hands,[],flow,air=back,pressure=recovery)
    if k==1:
        a=rise('bơm xong',5.3,.55)*(1-rise('Mình thử',10,.7,-.68))
        for i in range(3):
            roller(d,389+i*116,1175,54,i+.21*t,a)
        paper(d,mix(389,657,rise('lau bằng',7.36,1.58)),1175,a*rise('lau bằng',7.36,.42),.84)
        j=rise('lên cái cốc',1.9,.65)*(1-rise('điều hơi',3.7,.73))
        d.arrow(319,1270,695,1090,GOLD,10,j)
    for xx,pow_,is_alt in hands:
        a=alt if is_alt else hand
        for side in (-1,1):
            finger(d,xx,side,pow_,a,bool(is_alt))
    if k<=2:
        j=squeeze if k==1 else 1-rise('thử giữ',3.35,.9)
        for s in (-1,1):
            d.arrow(506+100*s,773,506+(225+17*sin(4*t))*s,773,GOLD,9,j)
        d.orbit(162,1373,36+19*sin(4*t),9,GOLD,.86*j,5)
        d.ball(858,1048+5*sin(4*t),12+4*sin(4*t),WATER,j)
    if k==2:
        j=rise('bị bịt kín',9.02,.47)*(1-sm(t,15,16))
        d.arrow(x+60,780,x+150,780,GOLD,9,j)
        drop(d,858,1041,right,rise('giọt rơi',15.75,.89),19)
    if k==3:
        b=rise('vừa được',3.5,.64)*(1-rise('không khí',8.41,.74))
        d.arrow(421,816,421,740,GOLD,8,b)
        d.arrow(421,913,421,989,GOLD,8,b)
        d.tag('Áp suất giảm',427,1072,35,GOLD,b)
        p=rise('không khí',8.4,.59)*(1-sm(t,13,14))
        for s in (-1,1):
            xx=162+s*64
            d.arrow(xx,1105,xx,left-15+6*sin(5*t),GOLD,8,p)
        d.tag('Không khí',335,1189,34,GOLD,p)
        d.arrow(231,1165,231,1026,PALE,8,rise('giúp đẩy',10.9,.65))
        drop(d,858,1041,right,rise('có nước ra',14.66,.93))
    if k==4:
        d.arrow(804,793,682,793,ROSE,10,back*(1-sm(t,5.7,6.4)))
        for a,b in [(10.44,11.17),(12.38,13.12),(13.81,14.61)]:
            drop(d,858,1041,right,sm(t,a,b))

def pump(d,rise):
    k,t=d.k,d.t
    bend=frame=ax=extension=one=arm=extra=third=1
    base=2.5*pi
    fast=highlight=handed=wind=move=air=scale=0
    a=1
    outflow=0
    if k==5:
        bend=rise('uốn đoạn',.25,2.25)
        frame=rise('kê sát',3.13,1.43)
        ax=rise('đóng một',6.24,.81)
        arm=rise('đầu cánh tay',7.88,1.17)
        one=rise('gắn một',9.42,.90)
        extension=extra=third=0
        move=rise('quay thử',16,1.52)
        base=4.08+.42*move
        wind=move*.07
    elif k==6:
        part=rise('Bánh lăn',.05,4.57)
        change=rise('kéo dài',10.0,3.32)
        base=4.50+2.63*part+(.5*pi+2*pi-7.13)*change
        extra=rise('gắn thêm',6.68,.80)
        third=rise('gắn thêm',6.68,.80,.69)
        extension=rise('kéo dài',10.,1.05)
        wind=.21*sm(t,0,2.38)+.09*change
        air=.42*sm(t,4.,5.56)*(1-sm(t,7.63,9.74))
        highlight=rise('Nhìn khoảng',14.6,.64)
        outflow=part*22+change*8
    elif k==7:
        lapse=rise('được đưa',4.25,2.47,-.70)
        advance=rise('đầu kia',5.82,4.23)
        fast=rise('quá nhanh',10.91,1.44,-.2)
        base+=.17*t+.14*lapse+.88*advance+1.50*max(0,t-10.74)*fast
        wind=(base-2.5*pi)*.159
        highlight=1-sm(t,5.7,6.6)
        outflow=32+min(70,7*t)
    else:
        base=2.5*pi-.38+.38*sm(t,0,1.2)
        wind=.05*sm(t,0,1.2)
        outflow=105
        handed=rise('nhấc nguyên',2.86,1.24)
        scale=rise('nếu ống',7.67,.87)
        frame=1-handed
        a=1-scale
    lower=glass(d,162,1403,113-outflow*.7,1-a+.55)
    upper=glass(d,858,1270,40+outflow,1)
    if k==5 or k==6:
        times=[(16.5,17.54)] if k==5 else [(.66,1.63),(2.28,3.18),(12.7,13.49)]
        for l,r in times:drop(d,858,1042,upper,sm(t,l,r))
    if k==7:
        drop(d,858,1042,upper,(wind*5.8)%1,16-6*fast)
        d.arrow(254,1188,254,1085,PALE,8,sm(t,5.8,6.9)*(1-sm(t,10,10.9)))
    if k==8:drop(d,858,1042,upper,sm(t,0,1.29))
    race(d,frame,extension)
    rollers=[(j,base-j*PERIOD,b) for j,b in enumerate([one,extra,third]) if b>.01]
    arms=[(arm,base,arm*a)]+[(1,u,v*a) for _,u,v in rollers[1:]]
    tubing(d,bend,[],rollers,wind-.12*air,a=1-handed,air=air,
           fast=fast,lift=146*handed,halo=highlight,extension=extension)
    drive(d,ax*a,arms,[(j,u,v*a) for j,u,v in rollers])
    if k==5:
        # Show the two walls touching, their common boundary remaining outside the roller.
        focus=rise('khoảng cách',11.96,.7)*(1-move)
        gx,gy=xy(X,Y,R+22,base)
        d.dot(gx,gy,42,GOLD,focus,5)
        guide(d,X,Y,118,4.1,sm(t,15.79,16.27),1.4)
        if focus:
            d.tag('Kín',144,692,44,GOLD,focus)
            d.arrow(196,692,gx-52,gy-14,GOLD,7,focus)
    if k==6:
        warn=sm(t,3.98,4.5)*(1-sm(t,6.44,7))
        d.arrow(593,591,414,591,ROSE,8,warn)
        d.tag('Ống mở',X,1178,41,ROSE,warn)
        d.arrow(X-25,584,X-8,664,GOLD,8,highlight)
    if k==7:
        guide(d,X,Y,117,4.4+sin(t)*.4,1,1.47)
        # Two simultaneous pinch marks disappear when only one carry roller remains on the bed.
        for j,ang,vis in rollers:
            if pi<ang%(2*pi)<2*pi:
                q=ang%(2*pi)
                d.dot(*xy(X,Y,R+18,q),34,GOLD,highlight,5)
        goal=rise('quá nhanh',10.94,.69)
        if goal:
            for i,x in enumerate([408,608]):
                d.dot(x,1311,62,DARK,goal)
                h=54 if not i else 54-29*fast
                d.l(x-25,1311,x+25,1311,TUBE,h*2,goal)
                d.l(x-25,1311,x+25,1311,WATER,h*2-18,goal)
                d.tag('Vừa tốc độ' if not i else 'Quá nhanh',x,1411,31,GOLD if i else PALE,goal)
    if k==8:
        wipe=rise('lấy khăn',4.86,.38)*(1-scale)
        checkpoints=[xy(X,Y,AX,base-PERIOD*i) for i in [2,1,0]]
        if wipe:
            x,y=along(checkpoints,rise('lấy khăn',4.86,1.96))
            paper(d,x+9*sin(22*t),y+8*cos(20*t),wipe)
        if scale:
            x,y=X,927
            d.dot(x,y,206,DARK,scale)
            d.dot(x,y,196,TUBE,scale)
            d.dot(x,y,155,WHITE,scale)
            d.dot(x,y,143,BLUE,scale)
            d.dot(x,y,125,WATER,scale)
            for j in range(12):
                z=2*pi*j/12+t*.13
                d.dot(*xy(x,y,60+37*sin(3*j+1.4*t),z),7,PALE,.8*scale)
            d.tag('Thành ống',278,659,37,WHITE,scale)
            d.arrow(332,693,x-98,y-139,WHITE,7,scale)
            d.tag('Nước màu',739,704,37,PALE,scale)
            d.arrow(701,749,x+71,y-42,PALE,7,scale)
            paper(d,X,1274,scale)
        photo=rise('Đây là cách',12.84,.64)
        if photo:
            d.rect(540,960,1120,2000,THEME[1],photo)
            d.photo('pump','Hannes Grobe · CC BY 3.0',510,957,864,608,photo,0)
            d.tag('Bơm nhu động hai con lăn',510,1330,41,PALE,photo)
