"""Bản 2. Lắp đầu gắp dưới cùng một trục, rồi thử với cùng quả trứng."""
from math import sin,cos,sqrt,atan2,pi,tau
import numpy as np
from core.visual import vector_layer,stamp,ease as E,dots
from core.engine import blit,text,F_SB

def lerp(x,y,t):return x+(y-x)*t
def window(u,a,b,c,d):return E(u,a,b)*(1-E(u,c,d))
def clamp(t):return min(1.,max(0.,t))
def arrow(d,x,y,X,Y,c='ffcf64',w=8):
    r=((X-x)**2+(Y-y)**2)**.5
    if r<3.6*w:return
    with d.group(X,Y,r=atan2(Y-y,X-x)):
        d.line(c,w,(-r,0),(-2*w,0))
        d.shape(c,(0,0),(-3.1*w,-1.73*w),(-3.1*w,1.73*w))
def screw(d,x,y,r=13):
    d.oval('061729',x,y,r*1.27)
    d.oval('ffffff/89acba/244155',x,y,r,k=2)
    d.line('1a4053',.34*r,(x-.47*r,y+.36*r),(x+.47*r,y-.36*r))
steel='264a60/baddde/467387'
jade='50e9cb/0c9e94/045069'
amber='ffae54'
ice='68efff'
teal='66ffcc'
white='fff2da'
def lab(d):
    d.rect('071429/113047/06182c',0,0,1080,1920)
    d.oval('185162/10283a',521,1050,808,780,k=3,a=.44)
    for i in range(20):
        d.rect('95edff',35,524+i*60,1010,1,a=.069)
        if i<=16:d.rect('8bdbff',60+i*60,500,1,1160,a=.066)
    for x in (44,1036):
        for y in range(580,1650,32):
            d.rect('87e7ed',x-(11 if x>540 else 0),y,11 if (y-580)%128==0 else 4,2,a=.30)
    for i in range(3):d.line('ffaa5e',7,(87+i*25,179),(100+i*25,158))
    d.rect('4dbcb8',184,167,802,2,a=.46)
    d.rect('4dbcb8',82,1712,920,2,a=.52)
def label(d,labels,word,x,y,c=white,to=None,size=41,a=1):
    if a<.02:return
    if to:
        side=1 if to[0]>x else -1
        sx=x+side*min(len(word)*size*.24,abs(to[0]-x)*.48)
        sy=y+31
        d.line(c,3,(x-side*min(90,len(word)*8),sy),(sx,sy),to,a=.79*a)
        d.oval('081b2c',*to,9,a=a)
        d.oval(c,*to,6.5,a=a)
    labels.append((word,x,y,size,tuple(bytes.fromhex(c)),a))

# Viền trên vỏ dùng chung phương trình với hõm màng để không hở khi nâng.
R=98.;H=140.
def egg(d):
    top=[(R*sin(j*pi/52),H*(1-cos(j*pi/52))) for j in range(-26,27)]
    outline=top+[(111,228,64,277,0,277),(-64,277,-111,228,-98,140)]
    d.shape('fff7cd/ffdb99/b76631',*outline,k=2)
    d.oval('ffffdd',-18,128,80,131,k=3,a=.95)
    d.oval('ffffff',-35,89,26,53,k=3,a=.77)
    for n in range(67):
        y=36+(n*47)%210
        x=(((n*87)%157)-78)*sqrt(1-((y-139)/136)**2)
        d.oval('85481b',x,y,1+n%3,a=.32)
    for x,y,r in [(30,185,12),(46,199,6),(27,203,3)]:
        d.oval('813816',x,y,r,.8*r)
        d.oval('d57c37',x-3,y-3,r*.5,r*.23)
def tray(d):
    d.oval('040d22',535,1616,547,87,k=3)
    d.rect('254964/19314a/081729',63,1547,952,95)
    d.rect('7ad6c4/22596b',56,1524,968,32)
    for x in (277,755):
        d.oval('62bfae/184863',x,1526,159,29)
        d.oval('061424',x,1528,149,22)
        screw(d,x-162,1593);screw(d,x+162,1593)
        d.rect('64b8b1',x-120,1594,240,3,a=.65)
    d.rect('dc8e47/ffdf90/c2804d',507,1461,18,147,k=1)
    d.oval('ffcd69',516,1462,10)
def rail(d):
    d.rect('011327',57,521,965,60)
    d.rect(steel,58,527,964,42)
    d.rect('113146',70,542,940,16)
    for x in (83,997):screw(d,x,548,15)
def arm(d,x,y):
    # y = contact between robot socket and air fitting
    d.rect('092036',x-34,590,68,max(1,y-629))
    d.rect(steel,x-27,590,54,max(1,y-615),k=1)
    d.rect(jade,x-72,553,144,75)
    for sign in (-1,1):screw(d,x+sign*49,591)
    d.rect('0c3245',x-46,623,92,max(15,(y-666)*.47))
    d.rect(jade,x-39,631,78,max(8,(y-678)*.47),k=1)
    d.rect(jade,x-87,y-80,174,69,k=1)
    d.rect('83f6d1',x-74,y-65,148,4,a=.68)
    for sign in (-1,1):screw(d,x+sign*54,y-39,12)
    d.rect(steel,x-76,y-15,152,18)
    d.rect('031b32',x-51,y-8,102,12)
    for s in (-1,1):d.rect('ffce79',x+s*62-7,y-15,14,27)
def claw(d,v):
    d.rect(steel,-50,0,100,46,k=1)
    d.rect(jade,-109,40,218,47)
    for s in (-1,1):
        with d.group(s=s,sy=1):
            gap=145-69*v
            d.line('0b2338',50,(71,65),(gap+26,152),(gap+26,303),(gap+16,353))
            d.line(steel,37,(71,65),(gap+26,152),(gap+26,303),(gap+16,353))
            d.rect('2bb7ac/0c676c',gap,313,32,49)
            for j in range(4):d.rect('6eebcb',gap+2,319+10*j,16,3)
            screw(d,71,65,17);screw(d,gap+26,152,12)
def cup(d):
    d.oval('06192c',0,128,123,27,k=3)
    d.oval('d2bb90',99,6,57,64)
    d.oval('103448',100,5,38,42)
    d.shape('fff7d6/e99353/9b4331',(-123,-69),(-101,94),(-83,127,83,127,101,94),(123,-69),k=1)
    d.oval('fff0cb',0,-67,124,36)
    d.oval('612819',0,-65,115,28)
    for i in range(53):
        x=i*73%208-104
        y=-68+((i*41)%44-22)*sqrt(1-(x/110)**2)
        d.oval(['c47737','401813','924023'][i%3],x,y,7,5)
    with d.group(r=.43):
        d.oval('552118',14,41,27,37)
        d.line('ffbd63',4,(11,10),(31,38,0,55,16,72))

# Stable particles per column, with a moving free surface. Slopes follow gravity.
_rng=np.random.default_rng(308)
N,M=32,30
xx,yy=np.meshgrid(np.arange(N),np.arange(M))
gx=(((xx+.48+(.36*(yy%2))+.32*_rng.uniform(-1,1,(M,N)))/N)*2-1).ravel()*.968
gy=((yy+.47+.25*_rng.uniform(-1,1,(M,N)))/M).ravel()
ga=_rng.random(gx.size)*tau
gb=_rng.integers(0,5,gx.size)
gr=_rng.uniform(.80,1.15,gx.size)
ang=(ga[:,None]+np.array([0,1.37,2.68,3.95,5.23])[None,:])
verts=np.stack([np.cos(ang),np.sin(ang)*.86],axis=-1)
def border(frac,h,w):
    # Upper edge and continuous underside of the membrane for each horizontal sample.
    v=np.abs(frac);x=v*w
    top=155*(1-np.sqrt(np.maximum(0,1-np.maximum(0,(v-.25)/.75)**2)))+44*np.minimum(1,np.maximum(0,(v-.25)/.60))
    free=199+131*np.sqrt(np.maximum(0,1-v*v))
    inside=208+H*(1-np.sqrt(np.maximum(0,1-np.minimum(1,x/R)**2)))
    outside=199+149*np.sqrt(np.maximum(0,1-(np.maximum(0,x-113)/(w-113))**2))
    held=np.where(x<=R,inside,outside)
    return top,free*(1-h)+h*held
def coffee(d,x1,x2,top,bottom,h,vac,fill,roll,u,motion):
    # Draw the powder as many small irregular broken grains, never whole beans.
    def surface(z,T,B):
        bias=roll*z*83 + (1-fill)*13*np.abs(z)
        return np.minimum(B,np.maximum(T+7,335-228*fill-44*h+6*vac+bias))
    s=surface(x1,top,bottom)
    ok=np.flatnonzero(bottom>s+1)
    if len(ok)<2:return
    lo,hi=ok[0],ok[-1]
    up=list(zip(x2[lo:hi+1],s[lo:hi+1]))
    under=list(zip(x2[lo:hi+1],bottom[lo:hi+1]))
    d.shape('9a4f28/6c321c/451b14',*up,*under[::-1])
    d.line('feb060',3,*up)
    w=x2[-1]
    dx=-.19*roll*(1-gx**2)*gy + .083*h*np.sin(gx*pi)*(1-gy)
    z=gx+dx
    x=z*w
    T,B=border(z,h,w)
    A=surface(z,T,B)
    y=B-gy*296
    y+=np.sin(ga+u*5)*motion*3*(1-vac)
    ok=(y>A+4)&(B-y>5)
    pts=verts*(gr[:,None,None]*(6.5+vac*.25))+np.stack((x,y),axis=-1)[:,None,:]
    for j,c in enumerate(['54200f','cb7940','a95e31','391917','e19252']):
        cells=pts[ok & (gb==j)]
        if len(cells):
            d.paint(cells[:,[0,1,2,0,2,3,0,3,4],:].reshape(-1,2),c)
def sac(d,u,fill=1,h=0,vac=0,roll=0,cut=1,motion=0,glow=0):
    w=174+h*33-vac*9
    # Add samples at tangent points between shell and outside lips, both sides.
    z=np.unique(np.r_[np.linspace(-1,1,89),R/w*np.sin(np.linspace(-pi/2,pi/2,39))])
    x=z*w
    top,bt=border(z,h,w)
    A=list(zip(x,top));B=list(zip(x,bt))
    rim=A+B[::-1]
    d.shape('fea748/d36d25/aa3424',*rim,k=1)
    d.shape('123040/6c4a36/814321',*rim,k=0,a=cut)
    if fill>.001:coffee(d,z,x,top,bt,h,vac,fill,roll,u,motion)
    d.line('ff913e',10,*B)
    for sign in (-1,1):
        v=np.nonzero(sign*x>37)[0]
        d.line('ffa149',9,*[A[i] for i in v])
        with d.group(s=sign,sy=1):
            d.line('ffc06d',9,(44,-50),(44,1),(59,10))
            d.line('fff6c5',3,(40,-50),(40,0))
    d.line('ffe1a0',3,*B)
    d.line('fff0b1',5,*A[4:19],a=.73)
    d.line('ffe598',20,*[p for p in B if abs(p[0])<114],a=glow*.55)
    d.line('ffefb7',5,*[p for p in B if abs(p[0])<114],a=glow)
    d.oval('ff9641',0,-52,54,10)
    d.oval('3a251e',0,-52,41,5)
    if vac>.02:
        d.line('ffc265',4,*A[2:23],a=vac)
        d.line('ffc265',4,*A[-23:-2],a=vac)

def sieve(d):
    d.rect('0b1c2e',-40,-6,80,14)
    for j in range(-35,36,7):
        d.line('fff694',2,(j-3,6),(j+3,-6))
        d.line('eefbf4',1.5,(j+3,6),(j-3,-6))
    for y in (-7,7):d.rect('f7e7b4',-42,y-1,84,2)
def pipe(d,y,base):
    d.rect('133d58',-36,y,72,base-y)
    for s in (-1,1):
        d.rect('77c3dd/d5f9ff/299ab0',s*31-6,y,12,base-y,k=1)
    d.rect('1e778b',-24,y,48,base-y,a=.68)
    d.rect('8ef8fe',-23,y,6,base-y,a=.65)
def band(d,t):
    for s in (-1,1):
        with d.group(s=s,sy=1,x=s*(1-t)*103):
            d.rect(steel,0,-42,60,32)
            d.rect('d0f7ff',0,-38,60,3)
            d.rect('0e374e',5,-30,34,10)
            for n in range(3):d.rect('7cb4c7',9+n*10,-30,4,10)
            screw(d,52,-25,8)
def bracket(d):
    pipe(d,-115,8)
    d.rect(steel,-51,-117,102,24,k=1)
    for s in (-1,1):d.rect('13324c',s*39-7,-116,14,16)
    stamp(d,sieve,0,9)
    band(d,1)
def funnel(d):
    d.shape('ecfff3/59c5be/1a6583',(-143,-179),(-28,-65),(-28,0),(28,0),(28,-65),(143,-179),k=1)
    d.oval('beece8',0,-179,147,24)
    d.oval('1d4e61',0,-179,131,16)
    d.line('ffffff',4,(-106,-159),(-15,-68),(-15,-6))
def pour(d,L,u):
    x=534;y=928
    roll=window(u,9.62,11.12,13.26,14.68)-window(u,13.26,14.68,16.42,18.01)
    fill=E(u,4.25,6.48)
    angle=-.44*roll
    with d.group(x,y+249,r=angle,s=1.69,anchor=(0,150)):
        sac(d,u,fill,roll=roll,cut=E(u,2.28,3.29),motion=window(u,4,5,6.5,7)+abs(sin(pi*roll)))
        f=-211*(1-E(u,.08,1.44))-470*E(u,6.62,7.71)
        if u<7.71:
            stamp(d,funnel,0,f,a=1-E(u,6.71,7.4))
            if 4<u<6.71:
                for j in range(68):
                    a=(u-4.02)*2.25-j/68
                    if -.04<a<5:
                        q=a%1
                        Y=-176+q*(501-226*fill)
                        X=sin(49*j)*(11+clamp((Y-15)/192)*58)
                        d.oval(['ee9245','69391b','bc601e'][j%3],X,Y,3.6,6.2,a=window(u,4,4.3,6.23,6.68))
            if 3.35<u<6.68:
                stamp(d,cup,232,-168,s=.66,r=-1.16,a=window(u,3.35,3.94,6.12,6.68))
                if 3.84<u<6.4:
                    for j in range(22):
                        q=(j/22+u*3)%1
                        d.oval('c97941' if j%2 else '66371b',152*(1-q),-148-64*sin(pi*q)-28*q+8*sin(j),6,5,a=window(u,3.84,4.19,6.06,6.4))
    if u<2.36:label(d,L,'Phễu',175,758,ice,(422,705),43)
    if 2.36<=u<4.21:label(d,L,'Cao su',173,866,amber,(310,1062))
    if 4.22<=u<6.84:label(d,L,'Cà phê xay',531,1577,amber)
    if 7.03<u<9.67:label(d,L,'Khoảng trống',536,649,ice,(572,1032),43)
    if u>=9.67:
        if abs(roll)>.15:arrow(d,540+181*roll,1560,540-181*roll,1560,amber,10)
        if u>17.64:label(d,L,'Hạt còn di chuyển được',540,1572,amber,size=41)
def fit(d,L,u):
    # The mesh gets its own close-up before it enters the balloon mouth.
    s=1.44+.55*window(u,5,7.5,13.35,14.6)
    x=536;y=1122-169*E(u,13.65,15.41)
    drop=E(u,14,15.64)
    tube=lerp(733+100*E(u,2.89,4.68),y+8,drop)
    with d.group(x,y,s=1.39):
        sac(d,u)
    if u<2.98:
        arrow(d,536,1016,536,737,ice,10)
        label(d,L,'Không khí',741,813,ice,size=43)
    if u>=2.86:
        with d.group(x,tube,s=s):
            pipe(d,-133+27*drop,0)
            if u>=7.65:
                e=E(u,7.65,10.02)
                stamp(d,sieve,198*(1-e),79*(1-e),a=E(u,7.65,8.11))
            if 5.25<u<7.67 or 10.53<u<13.83:
                for i in range(13):
                    q=(u*.82+i*.27)%1
                    y1=109-q*213
                    if u>10.53:y1=max(14+i%3*6,y1)
                    d.oval(['ea944d','ac5427','ffd48a'][i%3],16*sin(i*5),y1,4.9,5.2)
                    if u>10.53:
                        d.oval('8dfbff',12*cos(i),99-q*220,3.6)
        if 3.3<u<5.18:label(d,L,'Ống rỗng',774,625,ice,(579,693))
        if 5.23<u<7.56:label(d,L,'Hạt lọt vào ống',293,910,amber,(524,791),38)
        if 8.78<u<13.9:label(d,L,'Lưới mịn',803,758,'ffec91',(587,834),40)
        if 10.84<u<13.82:
            label(d,L,'Khí qua',265,630,ice,(519,706),39)
            label(d,L,'Hạt ở lại',251,924,amber,(509,872),39)
        if u>15.6:
            with d.group(x,y,s=1.39):band(d,E(u,15.63,17.49))
            label(d,L,'Đai siết',198,812,ice,(x-82-(1-E(u,15.63,17.49))*143,y-38))
            if u>17.29:label(d,L,'Kín quanh ống',801,686,amber,(604,y-49),38)

def opening(d,L,u):
    stamp(d,tray,0,0);stamp(d,rail,0,42)
    stamp(d,egg,277,1270)
    if u<3:arrow(d,418,1374,739,1374,amber,10)
    y=766+199*window(u,2.73,4.65,5.23,6.37)+157*window(u,6.85,8.33,9.31,10.63)
    arm(d,277,y)
    if u<12.66:
        held=window(u,3.49,4.87,5.53,6.3)+window(u,6.82,8.44,9.23,10.41)
        with d.group(277+891*E(u,11.39,12.75),y+87*E(u,10.74,11.4)):
            claw(d,held)
        if 5.2<u<6.45:
            for s in (-1,1):arrow(d,277+s*127,1324,277+s*154,1162,'ff7651',7)
        if 7.23<u<9.61:
            for s in (-1,1):arrow(d,277+s*212,1264,277+s*100,1264,'ff854b',9)
        if 10.43<u<11.91:label(d,L,'Khớp nối',640,724,teal,(353,766))
    if u>12.56:
        with d.group(679,744+184*(1-E(u,12.58,14.07)),s=1.12*max(.02,E(u,12.56,13.99))):
            sac(d,u,fill=0,cut=.26)
        if u>14.02:label(d,L,'Bóng bay',677,949,'52200d',size=45)
        if u>15.21:
            stamp(d,cup,678+418*(1-E(u,15.21,16.72)),1251,s=1.03)
            if u>17.26:label(d,L,'Cà phê xay',683,1425,white)

def pump(d):
    d.rect('091524',-94,68,188,19)
    d.rect('1d616f/52c9be/176477',-100,-66,200,138)
    d.rect('acfff1',-93,-64,186,5)
    d.rect('09314c',-86,-47,172,101)
    d.oval('6691a0/1a4352',-27,2,47)
    d.oval('0a2032',-27,2,41)
    for j in range(6):d.rect('44778a',32,-34+13*j,39,6)
    d.rect(steel,-113,-22,19,44,k=1)
    for j in (-78,78):screw(d,j,62,6)
def tubing(d,nodes):
    for c,r in [('061d30',42),('74c9d3',35),('14394b',25),('176084',16)]:
        d.line(c,r,*nodes)
def flow(d,nodes,u,reverse,fade):
    if fade<.005:return
    pts=np.array(nodes,dtype=float)
    lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    dist=((np.arange(17)*56+(-1 if reverse else 1)*u*256)%952)
    s=dist[dist<lengths[-1]]
    X=np.interp(s,lengths,pts[:,0]);Y=np.interp(s,lengths,pts[:,1])
    dots(d,'89feff',X,Y,np.ones_like(X)*7,a=fade)
def air_path(d,x,y,u,mode,vac,amount,show=1,spin=0):
    # Three-way valve. Outlet at bottom. Right side goes to pump, left to room.
    V=575;Y=695
    sign=1 if mode>=.5 else -1
    joint=x+72 if x+72<V else x-72
    bend=y-67
    line=[(x,y-57),(x,bend),(V+(x-V)*.14,bend),(V,bend-15),(V,Y+30)]
    if abs(x-V)<40:line=[(x,y-57),(V,Y+30)]
    if show>.005:
        pts=np.array(line)
        if show<.99:
            f=clamp(show*1.67)
            pts=pts[0]+(pts-pts[0])*max(.02,f)
        tubing(d,[tuple(pt) for pt in pts])
    if show<.54:return
    tubing(d,[(V,Y),(V-148,Y)])
    if show>.62:
        tubing(d,[(V,Y),(V+180*clamp((show-.62)/.25)+12,Y)])
        stamp(d,pump,878,Y,a=E(show,.74,.99))
        if show>.9:
            with d.group(851,Y+2,r=spin):
                for j in range(6):
                    with d.group(r=j*pi/3):d.shape('89f4d6',(0,-8),(0,-37),(23,-27),(9,-4))
                d.oval('f4d37a',0,0,10)
            d.oval(teal if mode>.85 else '45667d',946,Y-31,7)
    d.oval('26364e',V,Y,71)
    d.oval(steel,V,Y,66,k=2)
    d.oval('0b2439',V,Y,52)
    d.line('544a3e',13,(V-48,Y),(V+48,Y))
    d.line('2cbebf',18,(V,Y+57),(V,Y),(V-54+108*mode,Y))
    d.line('ff7661',8,(V-44*sign,Y-13),(V-44*sign,Y+13))
    d.oval('fff6b8',V,Y,9)
    with d.group(V,Y,r=(mode-.5)*1.3):
        d.line('ffb357',16,(0,-53),(0,-97))
        d.oval('ffe395/e47a32',0,-93,18,k=2)
    if amount>.005:
        flow(d,[(x,y+77),(x,y+7)]+line+[(V,Y),(V+sign*168,Y)],u,sign<0,amount)
        for j in range(8):
            q=(u*.94+j*.215)%1
            if sign>0:q=1-q
            d.oval('88fafa',x+sin(j*4)*q*86,y+12+q*111,5.6,a=amount)
        if sign<0:arrow(d,V-206,Y,V-137,Y,ice,7)

def pair(d,L,u,finish=False):
    stamp(d,lab,0,0)
    d.rect('66969e',539,622,2,913,a=.46)
    for j,x in enumerate((282,799)):
        h=1 if finish or j else 0
        v=1 if j or not finish else 0
        lift=105*E(u,19,20.22) if finish and j else 0
        y=1235-330+122*h-lift
        with d.group(x,y,s=1.02):
            stamp(d,egg,0,330-122*h)
            sac(d,u,h=h,vac=v,glow=.75,motion=.25*(1-v))
            stamp(d,bracket,0,0)
        if j and not finish:
            for s in (-1,1):arrow(d,x+s*197,1344,x+s*113,1344,teal,6)
        if j and finish and lift>30:arrow(d,985,1440,985,1300,teal,9)
        if not j and not finish:
            d.oval('fff598',x,1241,16)
        label(d,L,(['Mềm để ôm','Cứng để nhấc'] if finish else ['Hút trước','Ôm trước'])[j],x,658,teal if j else amber,size=48)
        if not finish:label(d,L,('Chạm một điểm','Ôm hai bên')[j],x,1595,white,size=39)

def control(k,u):
    x=277;lift=h=vac=mode=flowrate=spin=0
    y=834
    show=1
    if k==4:
        show=E(u,7.6,11.06)
        y+=102*(1-E(u,4.57,5.63))+68*window(u,5.94,6.48,6.51,7.32)
        mode=1-E(u,11.95,12.86)
        flowrate=.78*window(u,12.72,13.32,14.18,14.93)
    elif k==5:
        h=window(u,2.47,5.04,6.64,7.98)
        y+=106*window(u,1.06,2.45,7.83,8.86)+122*h+106*E(u,16.8,17.82)
        mode=E(u,11.38,12.31)
        vac=E(u,12.42,14.75)
        spin=max(0,u-11.8)*6.4
        flowrate=window(u,12.18,12.6,14.36,15.51)
    elif k==6:
        mode=1-E(u,1.35,2)+E(u,7.98,8.57)
        h=E(u,4.32,6.18)
        y=940+122*h
        vac=1-E(u,2.01,3.55)+E(u,11.83,17.53)
        flowrate=window(u,1.96,2.35,3.27,4.1)+window(u,8.51,9.14,13.17,14.98)
        spin=6.4*(min(1.69,u)+max(0,u-8.43))
    elif k==7:
        lift=189*E(u,18.88,20.43);x+=478*E(u,22.44,24.28)
        vac=h=mode=1;spin=6.4*u
        y=1062-lift
    elif k==8:
        x=755;lift=189*(1-E(u,0,1.29))
        mode=1-E(u,4.77,5.94);spin=6.4*min(5.68,u)
        flowrate=window(u,6.08,6.56,8.22,9.12)
        vac=1-E(u,6.61,9.6)
        h=1-E(u,10.32,11.57)
        y=940+122*h-lift-106*E(u,11.58,12.83)
    return x,lift,y,h,vac,mode,flowrate,show,spin
def stage(d,L,k,u):
    if k==7 and u<5.91:
        pair(d,L,u)
        return
    if k==8 and u>=16.37:
        pair(d,L,u,True)
        return
    x,lift,y,h,vac,mode,rate,show,spin=control(k,u)
    contact=y+330-122*h
    z=1.;cx=540.;cy=1060
    if k==5:
        zm=window(u,2.21,3.69,8.25,10.12)+E(u,16.33,18.05)
        z=1+zm*.65;cx-=231*zm;cy+=147*zm
    if k==6:
        zm=1-E(u,0,1.7)
        z=1+.65*zm;cx-=231*zm;cy+=147*zm
        magnify=E(u,9.66,11.04)
        z+=.92*magnify;cx-=263*magnify;cy+=84*magnify
    if k==7:
        zoom=1-E(u,17.56,19.2)
        z+=zoom*1.05;cx-=263*zoom;cy+=209*zoom
    if k==8:
        zoom=window(u,3.4,4.88,8.21,9.77)
        z+=zoom*.51;cx+=116*zoom;cy-=174*zoom
    def screen(X,Y):return (540+(X-cx)*z,1060+(Y-cy)*z)
    with d.group(540,1060,s=z,anchor=(cx,cy)):
        stamp(d,tray,0,0)
        stamp(d,rail,0,42)
        d.oval('000b13',x,1526,92-lift*.18,17,k=3)
        stamp(d,egg,x,1270-lift)
        arm(d,x,y-116-(133*(1-E(u,2.64,4.13)) if k==4 else 0))
        glow=window(u,15.64,16.66,21.36,22.56) if k==4 else .93*h
        motion=0
        if k==5:motion=window(u,2.27,2.98,4.61,5.77)+window(u,6.6,7.44,7.86,8.87)
        if k==6:motion=window(u,2,3.7,6.37,7.26)+window(u,13.16,14.59,16.64,17.77)
        if k==8:motion=window(u,8.28,9.52,11.69,12.81)
        with d.group(x,y):
            sac(d,u,h=h,vac=vac,motion=motion,glow=glow)
            stamp(d,bracket,0,0)
        air_path(d,x,y,u,mode,vac,rate,show,spin)
        if k==4 and 16.71<u<22.26:
            d.line('fff6ab',5,(x-50,contact+3),(x,contact+8),(x+50,contact+3))
        if k==5 and 3.17<u<5.87:
            for s in (-1,1):arrow(d,x+s*25,contact-59,x+s*148,contact-23,amber,7)
        if k==5 and u>17.53:
            d.oval('ff7c45',x,contact,32,26,k=3,a=.81)
            d.oval('fff7b2',x,contact,9)
        if k==6 and u>14.39:
            push=E(u,14.39,15.59)
            for sign in (-1,1):
                for dy in (116,179,243):
                    arrow(d,x+sign*(270-14*push),y+dy,x+sign*(222-11*push),y+dy,ice,5.3)
        if k==7 and u<18.37:
            for s in (-1,1):
                pts=[(x+s*R*sin(a*pi/180),1270+H*(1-cos(a*pi/180))) for a in range(39,91,3)]
                d.line('ff8432',12,*pts);d.line('ffdf74',4,*pts)
                if 7.71<u<9.66:arrow(d,x+s*170,1385,x+s*106,1385,amber,6)
                if 11.5<u<14.25:
                    arrow(d,x+s*82,1417,x+s*67,1341,'16394a',9)
                    arrow(d,x+s*82,1417,x+s*68,1346,teal,5.2)
            if 9.66<u<11.54:arrow(d,x,1396,x,1507,'ff8764',7)
            if 15.48<u<18.13:
                pts=[(x+R*sin(a*pi/180),1270+H*(1-cos(a*pi/180))) for a in range(-47,48,3)]
                d.line('74ecf0',8,*pts)
                arrow(d,x,1346,x,1280,'173649',8)
                arrow(d,x,1346,x,1285,ice,5)
        if k==7 and 20.08<u<22.72:
            d.line('60fce1',5,(x-100,1524-lift),(x+100,1524-lift))
            arrow(d,x,1512,x,1556-lift,teal,6)
    # Keep the caption area distinct from the magnified cross-section.
    if z>1.01:
        d.rect('08162a/102b40',0,0,1080,526)
        for i in range(14):d.rect('102b40',0,526+i*5,1080,5,a=1-i/14)
        d.rect('66aaa7',83,169,914,2,a=.53)
        d.rect('091c30',0,1676,1080,248)
        d.rect('66aaa7',83,1710,914,2,a=.53)
    if k==4:
        if u<4.45:label(d,L,'Khớp tay máy',706,681,teal,(x+54,y-116-133*(1-E(u,2.64,4.13))))
        if 2.62<u<4.45:label(d,L,'Cổ ống',680,993,ice,(320,y-76))
        if 4.58<u<7.41:arrow(d,554,y+56,554,y+258,teal,9)
        if 8.11<u<11.82:
            if u<9.42:label(d,L,'Ống khí',794,966,ice,(472,y-67))
            if u>=9.03:label(d,L,'Van',633,913,amber,(586,744))
            if u>=10.28:label(d,L,'Bơm hút',885,913,ice,(879,763))
        if 12.06<u<14.93:label(d,L,'Khí ngoài',788,929,ice,(410,695))
        if 15.23<u<22.42:label(d,L,'Đáy túi kín',752,1122,amber,screen(x+25,contact),45)
    if k==5:
        if 3.57<u<6.44:label(d,L,'Túi mềm',761,620,amber)
        if 8.9<u<10.5:label(d,L,'Trứng ở lại',765,1128,white,screen(x+49,1369))
        if 11.18<u<16.38:label(d,L,'Hút trước',811,1006,ice,screen(869,722))
        if 17.88<u<19.94:label(d,L,'Một điểm',840,1216,amber,screen(x,contact),39)
    if k==6:
        if 2.06<u<4.21:label(d,L,'Khí đi vào',778,957,ice,screen(490,696))
        if 5.37<u<7.76:label(d,L,'Ôm trước',775,1132,amber,screen(x+100,1362))
        if 8.47<u<9.73:label(d,L,'Bắt đầu hút',805,1013,ice,screen(865,740))
        if 10.19<u<13.04:label(d,L,'Khí đi ra',170,636,ice,screen(x,y-34),40)
        if 13.17<u<14.76:label(d,L,'Áp suất giảm',867,631,ice,screen(x+74,y+49),36)
        if 15.13<u<20.37:label(d,L,'Ép vào' if u<17.65 else 'Hạt kẹt lại',178,683,ice if u<17.65 else amber,(115,1091) if u<17.65 else (320,1112),size=39)
    if k==7:
        if 6.17<u<9.57:label(d,L,'Mép cao su',184,1442,amber,screen(x-95,1390),38)
        if 9.72<u<11.47:label(d,L,'Sắp trượt',829,1534,'ff936d',size=38)
        if 11.69<u<14.12:label(d,L,'Ma sát',817,1468,teal,screen(x+81,1402),41)
        if 15.53<u<17.7:label(d,L,'Khi kín',834,1468,ice,screen(x+31,1281),40)
        if 20.55<u<22.56:label(d,L,'Đã nhấc lên',790,1283,teal,(337,1434),42)
    if k==8:
        if 4.49<u<6.53:label(d,L,'Ngắt bơm',785,1050,amber,screen(655,695),42)
        if 6.77<u<8.42:label(d,L,'Khí trở vào',259,1045,ice,screen(528,695))
        if 9.45<u<11.21:label(d,L,'Túi mềm trở lại',279,1130,amber,screen(x-134,y+202),40)
        if 12.13<u<16.15:label(d,L,'Ô bên kia',317,1339,teal,screen(x-65,1421),41)
def draw(img,k,u,D):
    words=[]
    with vector_layer(img) as d:
        stamp(d,lab,0,0)
        if k==1:opening(d,words,u)
        elif k==2:pour(d,words,u)
        elif k==3:fit(d,words,u)
        else:stage(d,words,k,u)
    for name,x,y,size,color,a in words:
        blit(img,text(name,F_SB,size,color),x,y,a)
