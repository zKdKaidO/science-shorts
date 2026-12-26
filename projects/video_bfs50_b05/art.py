"""Bộ đếm thập phân. Góc quay tính theo nấc, mọi phần tử chung một trục dùng chung nấc."""
from core.minh_hoa import *

THEME = ('37CFB4','0B1825')
BRASS='FFD165'
JADE='70EDDC'
SKY='83BDFF'
ROSE='FC998A'
BLACK='061422'
STEP=pi/5
X=513
Y=1001
INK=BRASS
ACCENTS={1:['bảy','tám','chín'],4:['một chiếc màu vàng'],5:['Được mười rồi'],8:['một nấc']}
SFX=[dict(khung=k,t=t,am='tick',muc=-30,ly_do=s) for k,t,s in [
    (1,2.38,'Bánh đếm đến bảy'),(1,2.95,'Bánh đếm đến tám'),(1,3.58,'Bánh đếm đến chín'),
    (1,6.60,'Xoay về không'),(2,10.49,'Hai bánh bị kéo cùng lúc'),(5,2.73,'Nấc chín'),
    (5,7.46,'Khớp sang mười'),(6,14.04,'Lá lò xo rơi vào hõm'),(8,1.48,'Ba ô cửa cùng chốt')]]


def pt(x,y,r,z):
    return x+r*cos(z),y+r*sin(z)


def arc(d,x,y,r,start,end,c,w=7,a=1):
    if a<=.01:return
    dots=[pt(x,y,r,mix(start,end,i/18)) for i in range(19)]
    d.path(dots,c,w,a)
    z=end+(pi/2 if end>start else -pi/2)
    for h in [-.60,.60]:
        d.l(*dots[-1],*pt(*dots[-1],-3*w,z+h),c,w,a)


def screw(d,x,y,r,z,a=1):
    d.dot(x,y+2,r+1,BLACK,.7*a)
    d.ball(x,y,r,'CDDCE8',a)
    d.l(*pt(x,y,-r*.65,z),*pt(x,y,r*.65,z),BLACK,max(2,r*.23),a)


def cap(d,x,y,r,z=0,a=1):
    d.dot(x,y+5,r,BLACK,.75*a)
    for i in range(16):
        u=z+i*pi/8
        d.l(*pt(x,y,r*.86,u),*pt(x,y,r*.98,u),'E85040',.24*r,a)
    d.dot(x,y,.92*r,'FF896D',a)
    d.dot(x,y,.87*r,'BE352D',a)
    d.dot(x,y-2,.78*r,'F55840',a)
    d.dot(x,y-2,.65*r,'FFA284',a,2)
    for u in [0,pi]:
        d.l(*pt(x,y,.38*r,z+u),*pt(x,y,.25*r,z+u+1.2),'FFEFDF',.12*r,a)
        d.l(*pt(x,y,.25*r,z+u+1.2),*pt(x,y,-.38*r,z+u),'FFEFDF',.12*r,a)


def tray(d,times):
    t=d.t
    yy=1336+16*sm(t,7.6,8.1)*(1-sm(t,9.4,10.5))
    d.box(X,yy+7,774,111,'050F19',r=25)
    d.box(X,yy,774,111,'987048',r=22)
    d.box(X,yy-3,767,101,'F5BB77',r=20)
    d.box(X,yy-3,740,80,'563B31',r=14)
    for i in range(10):
        x=X+(i-4.5)*72
        d.dot(x,yy,32,'311E1C')
        land=times[i-6] if i>=6 else -4
        j=sm(t,land-.52,land)
        if j:
            cap(d,x,yy-92*(1-j)-9*sin(pi*sm(t,land,land+.2)),30,3*j+i*2.53,j)
    d.l(X-360,yy+38,X+360,yy+38,'F5CB8C',5)


def lug(d,x,y,r,z,c,a=1):
    if a<.01:return
    rim=[pt(x,y,r*b,z+h) for b,h in ((.815,-.214),(1.04,-.123),(1.11,-.085),(1.11,.085),(1.04,.123),(.815,.214))]
    d.poly([(xx,yy+r*.037) for xx,yy in rim],BLACK,a)
    d.poly(rim,c,a)
    d.path(rim[:4],W,max(2,r*.018),.48*a)
    d.path(rim[3:],BLACK,max(2,r*.022),.31*a)


def wheel(d,x,y,r,n,direction,tint,form,depth=1,teeth=1,signal=0,reverse=1,hollows=0,emphasis=0):
    """form='drive' single carry tooth, 'double' two axial layers, 'take' full follower."""
    z=STEP*n*direction
    if depth<.01:return
    d.dot(x+3,y+12,.93*r,BLACK,.51*depth)
    if form!='drive':
        for i in range(10):
            u=z+STEP*i
            a=depth
            if form=='double':
                # Rear receiving gear, hidden in the opaque axial cut-out on its left.
                a*=1-.91*signal*sm(-cos(u),.18,.7)
            lug(d,x,y,r,u,tint,a)
    if form=='drive':
        for i in range(9):
            q=teeth if not isinstance(teeth,list) else teeth[i]
            lug(d,x,y,r,pi+direction*(n-i-.5)*STEP,tint,depth*q)
    if form in ('drive','double'):
        u=pi+direction*(n-9.5)*STEP
        xg,yg=pt(x,y,r*1.02,u)
        if signal:
            d.glow(xg,yg,82,86,BRASS,depth*signal*(.27+.38*emphasis))
        if signal<1:lug(d,x,y,r,u,tint,depth*(1-signal))
        lug(d,x,y,r,u,BRASS,depth*signal)
        if emphasis>.01:d.dot(xg,yg,r*(.18+.07*(1-emphasis)),BRASS,depth*emphasis,4)
    for b,co in [(.876,tint),(.85,'153C52'),(.80,BLACK),(.76,'123047'),(.51,BLACK),(.463,'235169')]:
        d.dot(x,y,b*r,co,depth)
    d.dot(x,y,.78*r,tint,.6*depth,3)
    for i in range(10):
        u=z-i*STEP*direction-pi/2
        xx,yy=pt(x,y,r*.635,u)
        focus=1-sm(abs(cos(u)),.1,.285) if sin(u)<0 else 0
        if focus:
            d.dot(xx,yy,r*.171,tint,depth*focus)
        if i==0 or i==5:rev=1
        else:rev=reverse
        d.tag(str((i if rev>.5 else -i)%10),xx,yy,int(.255*r),BLACK if focus>.42 else W,depth*(.86+.14*focus)*abs(2*rev-1))
        d.l(*pt(x,y,r*.51,u+STEP/2),*pt(x,y,r*.74,u+STEP/2),tint,r*.012,depth*.39)
        d.l(*pt(x,y,r*.24,u),*pt(x,y,r*.36,u),BLACK,r*.102,depth*.55)
        if hollows:
            xx,yy=pt(x,y,r*.393,u+STEP/2)
            a=hollows if not isinstance(hollows,list) else hollows[i]
            d.dot(xx,yy,.086*r,'B6D8DA',depth*a)
            d.dot(xx,yy-2,.076*r,BLACK,depth*a)
    d.dot(x,y,r*.24,BLACK,depth)
    d.dot(x,y,r*.203,tint,depth)
    d.dot(x,y,r*.173,'285571',depth)
    screw(d,x,y,r*.133,.3+z,depth)
    # Fixed pointer at noon.
    xx,yy=x,y-r*.822
    d.poly([(x-.083*r,yy-r*.125),(x+.083*r,yy-r*.125),(x,yy)],W,depth)


def window(d,x,y,n,c,a=1,scale=1):
    if a<=.01:return
    w,h=116*scale,132*scale
    d.box(x,y+6,w+10,h+10,BLACK,a,23)
    d.box(x,y,w,h,c,a,18)
    d.box(x,y,w-10,h-10,'244658',a,14)
    d.box(x,y,w-20,h-20,BLACK,a,11)
    v=round(n)
    d.tag(str(v%10),x,y+(n-v)*45*scale,round(scale*88),W,a*(1-1.13*abs(n-v)))
    for sg in [-1,1]:
        d.l(x+sg*(w/2-8),y,x+sg*(w/2+3),y,c,4,a)


def mark(d,s,fallback):
    hit=d.when(s)
    return fallback if hit is None else hit


def detent(d,x,y,r,n,a):
    if a<.01:return
    # Spring is overlaid on the wheel's face. Ball rides a hump halfway between dimples.
    lift=sin(pi*n)**2
    tip=(x-r*(.393+.125*lift),y)
    left=x-r*1.378
    d.box(left,y-159,58,90,'325573',a,12)
    pts=[(mix(left,tip[0],j/17),mix(y-151,y,j/17)+33*sin(pi*j/17)*(1+.56*lift)) for j in range(18)]
    d.path([(xx,yy+6) for xx,yy in pts],BLACK,20,a)
    d.path(pts,'BC7837',17,a)
    d.path([(xx,yy-4) for xx,yy in pts],BRASS,6,a)
    screw(d,left,y-151,17,.55,a)
    d.dot(*tip,24,BLACK,a)
    d.ball(*tip,19,BRASS,a)


def closeup(d,x,c,sweep,a,up=True):
    """Two profiles moving together at the pitch point, then the lone tooth withdraws."""
    if a<.01:return
    y=1344
    d.box(x,y,515,208,'386076',a,32)
    d.box(x,y,506,200,BLACK,a,28)
    direction=-1 if up else 1
    off=(2*sweep-1)*direction
    for h in (-1,1):
        p=y+off*21+h*46
        d.poly([(x-111,p-30),(x-70,p-25),(x-2,p-12),(x-2,p+12),(x-70,p+25),(x-111,p+30)],c,a)
    p=y+off*23
    retract=68*off**2
    d.poly([(x+103+retract,p-40),(x+66+retract,p-31),(x-43+retract,p-14),(x-43+retract,p+14),(x+66+retract,p+31),(x+103+retract,p+40)],BRASS,a)
    d.arrow(x-173,y-direction*44,x-173,y+direction*44,c,9,a)
    d.arrow(x+204,y-direction*44,x+204,y+direction*44,BRASS,9,a)


def draw(d):
    t,k=d.t,d.k
    def rise(s,f,b=.7,lead=0):
        i=mark(d,s,f)+lead
        return sm(t,i,i+b)
    # Recessed enamel backplate with brass screws.
    d.box(X,Y,898,566,'051120',r=55)
    d.box(X,Y-7,896,555,'285065',r=51)
    d.box(X,Y-7,875,535,'132D3D',r=48)
    d.box(X,Y-7,846,504,'0C202E',r=38)
    for xx in (X-412,X+412):
        for yy in (Y-247,Y+233):screw(d,xx,yy,12,.39+.04*xx)
    if k==1:
        times=[mark(d,'bảy',2.15)+.12,mark(d,'tám',2.70)+.15,mark(d,'chín',3.4)+.12,mark(d,'số không',6.4)+.17]
        n=6+sum(sm(t,e-.35,e) for e in times)
        spread=rise('mình muốn',9.8,2)
        x=X+166*spread
        r=215-49*spread
        tray(d,times)
        if spread:
            xx=X-166
            d.dot(xx,Y,137,SKY,.44*spread,5)
            d.dot(xx,Y,113,SKY,.28*spread,2)
            screw(d,xx,Y,20,.85,spread)
            d.arrow(495,Y-60,423,Y-60,BRASS,9,spread,rise('báo',12.7,.5))
            d.tag('?',xx,Y-77,73,SKY,spread)
        wheel(d,x,Y,r,n,1,JADE,'drive')
        warn=rise('nặng trĩu',7.7,.4)*(1-spread)
        d.glow(x,674,120,110,ROSE,.45*warn)
        window(d,x,673,n,JADE if warn<.4 else ROSE)
        return
    if k>=7:
        trio(d,rise)
        return
    left=right=0
    gap=0
    r=170
    ready=rev=1
    signal=0
    teeth=1
    focus=0
    grab=0
    hollows=0
    pin=0
    join=0
    if k==2:
        ready=rise('Mình đặt',0,1.52)
        gap=42*(1-rise('cho hai vành',6.2,1.7))
        rev=0
        right=rise('lên một nấc',10,.74,-.17)
        left=right
    elif k==3:
        gap=42*rise('Gỡ',0,1.3)
        rev=0
        right=1-sm(t,1.3,2.2)+rise('không lên một',4,.51,-.03)+rise('lên hai',5.6,.51,-.08)+6*rise('hoàn toàn không',9.2,1.5,-.53)+rise('tám sang chín',10.8,.58,.04)
        focus=rise('đoạn ngắn',13,.7)
    elif k==4:
        rev=rise('chiều ngược lại',14.9,.8,-.33)
        gap=42*(1-rise('chín vừa hiện',8.2,2.55))
        right=9
        signal=rise('chừa đúng',5.35,.55)
        focus=signal*(1-.55*rise('đặt các số',12.7,.58))
        teeth=[1-rise('xóa hết',3.8,.32,.135*i) for i in range(9)]
    elif k==5:
        signal=1
        teeth=0
        grab=rise('đi thêm',6.25,1.40,-.16)
        right=8+rise('Chín',2.5,.51,-.17)+grab
        left=grab
        focus=.62+.31*sin(4*t)
        join=rise('Ghép',12.6,1.2)
    elif k==6:
        signal=1
        teeth=0
        grab=rise('đầu tròn leo',11.9,2.35,-.19)
        right=19+grab-9*(1-rise('mỗi lần',10.6,1.23,-.49))
        left=1+grab+.20*sin(11*t)*sm(t,1.9,2.8)*(1-sm(t,4.45,5.3))
        hollows=[rise('mười hõm',6.1,.31,.106*i) for i in range(10)]
        pin=rise('một lá',8.2,.89)
    x=X+r+gap
    xx=X-r-gap-(1-ready)*140
    if k==2:
        hi=sm(t,3.5,4.4)*(1-sm(t,7.2,8.2))
        for xp in [x,xx]:
            d.glow(xp,Y,205,205,JADE,.48*hi)
    wheel(d,xx,Y,r,left,-1,SKY,'take',ready,reverse=rev,hollows=hollows)
    wheel(d,x,Y,r,right,1,JADE,'drive',teeth=teeth,signal=signal,emphasis=focus*signal)
    if k==6:detent(d,xx,Y,r,left,pin)
    if k==3 and focus:
        d.arrow(x-104,Y+83,xx+127,Y+83,BRASS,8,focus)
        d.dot(*pt(x,Y,r,pi-STEP/2),38,BRASS,focus,5)
    if k==4:
        slide=sm(t,.1,1.15)*(1-sm(t,1.3,2.41))
        if slide:
            d.dot(x+74*slide,Y+70*slide,144,JADE,.5*slide,5)
            d.l(x,Y,x+74*slide,Y+70*slide,W,6,slide)
            d.dot(x+74*slide,Y+70*slide,20,W,slide,4)
    if k==2 or k==4:
        spin=sm(t,8.8 if k==2 else 15,9.7 if k==2 else 15.7)
        arc(d,x,Y,216,.04,1.05,JADE,8,spin)
        arc(d,xx,Y,216,pi-.04,pi-1.05,SKY,8,spin)
    if k==5:
        a=rise('thả cái nắp',4.5,.3)*(1-grab)
        if a:cap(d,x+112,Y+274+88*rise('nắp thứ',4.87,1.25),43,5*t,a)
        # Repeat the handoff under the wheels. Phase-linked profile and notch.
        a=rise('đúng lúc',8.3,.37)*(1-join)
        if a:
            sweep=rise('quét qua',9.42,2.22,-.16)
            closeup(d,X,SKY,sweep,a)
    if k==6:
        if pin:
            det=sin(pi*left)**2
            d.l(240,1370,796,1370,'395E79',18,pin)
            p=513-200*(grab-.5)
            dots=[(p+v,1340-42*cos(pi*v/200)**2) for v in range(-200,201,8)]
            d.path(dots,SKY,10,pin)
            d.l(311,1268,513,1312-42*det,BRASS,12,pin)
            d.ball(513,1312-42*det,23,BRASS,pin)
    window(d,mix(xx,X-64,join),673,left if k>=5 else -left,SKY if k!=2 or right<.5 else ROSE,ready)
    window(d,mix(x,X+64,join),673,right,JADE)
    if k in [2,3,4]:
        d.tag('Hàng chục',xx,1341,39,SKY,ready)
        d.tag('Đơn vị',x,1341,39,JADE)
    if k==5 and join:
        d.tag('10 nắp chai',X,1349,60,BRASS,join)


def trio(d,rise):
    t,k=d.t,d.k
    enter=rise('Sau hàng chục',2.4,1.44) if k==7 else 1
    show=rise('với tới',5.9,1.04) if k==7 else 1
    z=rise('về chín',8.8,1.20,-.54) if k==7 else 1
    step=rise('Cạch',0,1.42) if k==8 else 0
    n=2+7*z+step
    m=9*z+step
    r=136
    xx=X-r*2
    x=X+r*2
    f1=rise('răng vàng',10.9,.45) if k==7 else 1-sm(t,2.6,3.8)
    f2=rise('chiếc thứ',12.4,.45) if k==7 else sm(t,3.3,4.6)*(1-sm(t,6.3,7.1))
    if k==8:
        f1+=rise('răng duy nhất',15.8,.52)
        f2+=rise('báo sang',16.65,.5)
    wheel(d,xx,Y,r,step,1,ROSE,'take',show)
    wheel(d,X,Y,r,n,-1,SKY,'double',signal=enter,emphasis=f2)
    wheel(d,x,Y,r,m,1,JADE,'drive',teeth=0,signal=1,emphasis=f1)
    join=rise('ba cửa',7.2,1.05) if k==8 else 0
    for i,(cx,co,num,name,a) in enumerate([(xx,ROSE,step,'Trăm',show),(X,SKY,n,'Chục',1),(x,JADE,m,'Đơn vị',1)]):
        window(d,mix(cx,X+126*(i-1),join),684,num,co,a)
        d.tag(name,cx,Y+216,35,co,a)
    if k==8:
        arc(d,x,Y,175,.36,1.52,JADE,7,1-join)
        arc(d,X,Y,175,2.64,1.12,SKY,7,1-join)
        arc(d,xx,Y,175,.36,1.52,ROSE,7,f2)
        if t<1.4:
            cap(d,x+28,1290+113*sm(t,0,1.24),36,4*t,1-sm(t,1.02,1.40))
        if t<3.8:
            closeup(d,X,SKY,sm(t,1.9,3.3),sm(t,1.3,1.8)*(1-sm(t,3.37,3.8)))
        else:
            closeup(d,X,ROSE,sm(t,4.3,6.2),sm(t,3.8,4.3)*(1-sm(t,6.35,7.15)),False)
        j=rise('đếm cả trăm',11.1,.7)
        for i in range(10):
            cap(d,166+i*77,1352,27,1.4*i,j)
        if j:d.tag('× 10',X,1424,39,BRASS,j)
    else:
        for xg,f,c in [(X+r,f1,JADE),(X-r,f2,SKY)]:
            d.arrow(xg+35,790,xg+8,903,BRASS,9,f)
