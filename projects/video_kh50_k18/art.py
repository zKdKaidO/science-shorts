"""Jointed plush cat and torso cross sections; no live animal footage."""
from math import pi,sin,cos
from core.minh_hoa import sm,mix,along,A,W,R,C
THEME=('B1A1FF','191A35')
ACCENTS={1:['bốn chân'],2:['nửa sau xanh'],3:['ngược lại'],4:['sát trục'],5:['xoay được nhiều'],6:['thu vào'],7:['bằng không'],8:['chỗ đạp']}
SFX=[dict(khung=k,t=t,am='tick',muc=-30,ly_do=s) for k,t,s in [
(1,2.1,'Dừng ở bàn chân'),(3,14.87,'Trở lại dấu cũ'),(5,2.93,'Chân trước co lại'),(6,5.58,'Đổi vai hai cặp chân'),(7,6.76,'Nhìn hai dấu cuối')]]
IV='FFF1D1'; FUR='E2954F';BROWN='9B5035';YEL='FFCF59';SEA='49D4C7';INK='20223D'
def color(a,b,t):
    return ''.join(f'{round(mix(x,y,t)):02x}' for x,y in zip(bytes.fromhex(a),bytes.fromhex(b)))
def head(d,x,y,a):
    # Head in slight three-quarter view; its roll follows the shoulder pair.
    def p(z,h):
        return x+z*cos(a)-h*sin(a),y+z*sin(a)+h*cos(a)
    for i in [-1,1]:
        d.poly([p(i*95,-36),p(i*85,-124),p(9*i,-70)],FUR)
        d.poly([p(i*79,-50),p(i*78,-100),p(31*i,-64)],'E37771')
    d.l(*p(-22,0),*p(22,0),FUR,172)
    d.l(*p(-25,4),*p(24,4),'F6B46B',156)
    for i in [-1,1]:
        d.l(*p(i*18,-71),*p(i*15,-44),BROWN,10)
        d.dot(*p(40*i,-10),18,INK)
        d.dot(*p(40*i-5,-15),6,W)
        d.dot(*p(i*25,29),33,IV)
        for j in [1,2]:
            d.l(*p(i*53,22+j*6),*p(i*122,10+19*j),'FDF1BD',4)
        d.path([p(i*23*j/10,33+7*sin(j*pi/11)) for j in range(11)],INK,4)
    d.poly([p(-13,17),p(13,17),p(0,32)],'754044')
    d.l(*p(0,24),*p(0,33),INK,4)
def tail(d,x,y,phi,fade):
    pts=[(x+i*6.5,y+36*sin(phi)*i/22-100*sin(i*pi/23)) for i in range(23)]
    d.path(pts,'B76B3B',38,fade)
    d.path(pts,FUR,30,fade)
    for i in range(4,20,4):d.l(*pts[i],*pts[i+1],BROWN,32,fade)
    d.l(*pts[18],*pts[22],IV,34,fade)
def kitten(d,front,rear,zf,zr,bend=0,dye=1,y=898,tf=1):
    # Each torso rotates around a separate projected axis meeting at a flexible waist.
    cx=540;cy=y-48*bend
    tail(d,787,y+34*bend,rear,tf)
    ends=[]
    for i,(angle,ext,tint) in enumerate(((front,zf,YEL),(rear,zr,SEA))):
        direction=2*i-1
        color1=color(FUR,tint,dye);shadow=color(BROWN,'237D7C' if i else 'BD782B',dye)
        base=(cx+direction*213,y+38*bend)
        tilt=direction*bend*.38
        def p(z,h):
            return cx+z*cos(tilt)-h*sin(tilt),cy+z*sin(tilt)+h*cos(tilt)
        def limb(j):
            start=164*direction+31*j
            a=angle+j*.32
            length=90+100*ext
            z=direction*22*ext+23*j
            bendx=direction*43*(1-ext)
            h=length*cos(a)
            knee=p(start+.4*z+bendx,h*.56)
            end=p(start+z,h+13*j)
            c=color(shadow,color1,.32) if j<0 else color1
            d.path([p(start,18*cos(a)),knee,end],shadow,57)
            d.path([p(start,15*cos(a)),knee,end],c,47)
            d.l(*end,*p(start+z-18,h+13*j),IV if j>0 else 'CEB7A3',53)
            if j>0:
                d.dot(*p(start+z-12,h+13*j),10,'DB8F82')
            return end
        limb(-1)
        d.l(*p(direction*42,0),*p(direction*208,0),shadow,160)
        d.l(*p(direction*42,-3),*p(direction*208,-3),color1,150)
        for j in [64,91,118]:
            h=-49*cos(angle)
            d.l(*p(direction*j,h),*p(direction*(j+7),.35*h),shadow,11,.8)
        d.l(*p(direction*81,54*cos(angle)),*p(direction*161,54*cos(angle)),IV,24,.95)
        ends.append(limb(1))
    if dye>.01:
        d.dot(cx,cy,44,INK,dye)
        d.dot(cx,cy,33,'C4C1CD',dye)
        d.dot(cx,cy,14,'575576',dye)
    head(d,cx-304,y+67*bend,front)
    return ends
def axis(d,x,y,ori,a1,a2,c,r,txt):
    d.dot(x,y,r+20,'101427')
    d.dot(x,y,r+20,'8885B1',.62,4)
    def q(a,rr):
        return x+rr*sin(a),y+rr*cos(a)
    for j in range(5):d.l(*q(ori,j*r/5),*q(ori,(j+.47)*r/5),W,4,.73)
    for a,b,z,h in [(ori,ori+a1,r,c),(ori+a1,ori+a1+a2,r*.69,'FF9270')]:
        if abs(a-b)<.018:continue
        pts=[q(mix(a,b,j/36),z) for j in range(37)]
        d.path(pts,h,8)
        d.arrow(*pts[30],*pts[36],h,6)
    d.l(x,y,*q(ori+a1+a2,r*.88),c,8)
    d.dot(*q(ori+a1+a2,r*.88),13,c)
    d.dot(x,y,10,W)
    d.tag(txt,x,y+r+65,36,c)
def chair(d):
    t=d.t;x=532;y=1015
    e=sm(t,.76,3.64)-sm(t,5.28,7.46)+.72*sm(t,8.46,10.68)-.72*sm(t,12.16,14.69)
    def ext(g):return sm(g,.76,3.64)-sm(g,5.28,7.46)+.72*sm(g,8.46,10.68)-.72*sm(g,12.16,14.69)
    # Approximate moment of inertia = fixed torso term + two point masses at radius r.
    phi=sum(3.5/(1+4*ext(t*(i+.5)/96)**2)*t/96 for i in range(96))
    def p(a,b):return x+a*cos(phi)-b*sin(phi),y+a*sin(phi)+b*cos(phi)
    for j in range(5):
        a=j*2*pi/5
        d.l(x,y,x+192*cos(a),y+192*sin(a),'7379A3',24)
        d.dot(x+192*cos(a),y+192*sin(a),25,'383F67')
    d.dot(x,y,181,'5A5E91')
    d.dot(x,y,167,'777BC4')
    d.l(*p(-133,127),*p(133,127),'393E6C',56)
    d.l(*p(-99,2),*p(99,2),'5FE2C8',123)
    h=135+214*e
    d.dot(x,y,h,'DDD9FF',.41,3)
    for i in [-1,1]:
        hand=p(i*h,-68+68*e)
        elbow=p(i*(163+85*e),32)
        d.path([p(106*i,5),elbow,hand],'26918F',53)
        d.path([p(106*i,5),elbow,hand],'51C6B6',42)
        d.dot(*hand,29,'F4B684')
    d.dot(x,y,91,'EDAB7D')
    d.dot(*p(0,16),89,'4D3842')
    d.dot(*p(18,23),51,'634450')
    d.dot(x,y,16,A)
    d.tag('Dang tay',542,587,42,C,sm(e,.5,.71))
    d.tag('Thu tay',542,587,42,A,1-sm(e,.29,.49))
    arc=[(x+390*cos(-.53+i*.033),y+390*sin(-.53+i*.033)) for i in range(39)]
    d.path(arc,A,6)
    d.arrow(*arc[-4],*arc[-1],A,8)

def draw(d):
    t=d.t;k=d.k
    if k==4:chair(d);return
    if k==2:
        q=sm(t,3.08,5.38)
        drop=sm(t,9,14.52)
        kitten(d,pi,pi,1,1,0,q,862+305*drop)
        for j in [-1,1]:
            x=545+165*j
            d.tag('Vai' if j<0 else 'Hông',x,589,38,YEL if j<0 else SEA,q)
        d.arrow(976,903,976,1286,W,8,sm(t,7,11))
        d.l(178,1432,893,1432,'74799F',6,.66)
        return
    if k==3:
        a=2.28*sm(t,1.33,8.41)
        b=-2.28*sm(t,11.63,15.77)
        kitten(d,pi+a+b,pi-a-b,1,1,0,1,830)
        axis(d,326,1267,pi,a,b,YEL,90,'Vai')
        axis(d,766,1267,pi,-a,-b,SEA,90,'Hông')
        return
    first=3.02; recoil=.19
    if k==5:
        u=sm(t,11.36,17.95);v=0;f=1-sm(t,1.78,3.96);r=.53+.47*sm(t,4.12,5.74);b=sm(t,6.47,8.83)
    elif k==6:
        u=1;v=sm(t,9.45,15.94);f=sm(t,4.14,5.71);r=1-sm(t,5.41,6.96);b=1-sm(t,12.3,16)
    elif k==7:
        u=sm(t,.01,3.54);v=sm(t,3.69,6.48);f=sm(t,2.98,4.27);r=1-f+sm(t,6.75,8.17);b=1-sm(t,5.24,7.68)
    elif k==1:
        u=sm(t,6.68,8.12);v=sm(t,8.21,9.61);f=1-sm(t,6.06,6.91)+sm(t,7.78,8.66);r=1-sm(t,7.8,8.66)+sm(t,9.41,10.3);b=sm(t,6.43,7.68)-sm(t,9.15,10.44)
    else:
        u=sm(t,3.1,6.75);v=sm(t,9.35,14.64);f=1-sm(t,1.64,3.1)+sm(t,7.33,9.05);r=1-sm(t,7.84,9.59)+sm(t,14.67,16.5);b=sm(t,1.69,3.58)-sm(t,13.27,16.7)
    pf=pi+first*u-recoil*v;pr=pi-recoil*u+first*v
    dye=0 if k==1 else (1-sm(t,0,2.03) if k==8 else 1)
    hide=sm(t,12.49,14.23) if k==1 else 0
    Y=844 if k in [5,6,7] else 903+(u+v)*79
    feet=kitten(d,pf,pr,f,r,b,dye,Y,1-hide)
    if k in (5,6,7):
        axis(d,326,1261,pi,first*u,-recoil*v,YEL,87,'Vai')
        axis(d,766,1261,pi,-recoil*u,first*v,SEA,87,'Hông')
        if k in (5,6):
            side=int(k==6)
            d.dot(*feet[side],48+4*sin(t*3),W,sm(t,2+side*3,3+side*3)*(1-sm(t,10,11)),4)
    if k==1:
        d.dot(402,Y,79+5*sin(t*4),YEL,hide,5)
        d.tag('Vai',402,713,44,YEL,hide)
        d.arrow(402,760,402,Y-90,YEL,7,hide)
        for j in [0,1]:
            x,y=feet[j]
            d.arrow(x,y-140 if j==0 else y-127,x,y-43,A,7,sm(t,1.8,2.58)*(1-sm(t,5.4,6.03)))
    if k==8:
        for j in [0,1]:
            q=sm(t,2.03+6*j,3.86+6*j)*(1-sm(t,6.2+6*j,7.48+6*j))
            d.dot(*feet[j],49+5*sin(t*5),YEL,q,5)
        d.l(168,1435,922,1435,'737AC0',6,sm(t,14,16))
