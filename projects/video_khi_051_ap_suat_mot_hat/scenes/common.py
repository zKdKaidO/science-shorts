"""Hoạt hình thí nghiệm khí lí tưởng. Hình và số đo được tính từ thời gian cảnh."""
from math import pi, sin, cos, sqrt, atan2, tau, exp
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image
from core import engine as e
from core.hoat_hinh import in_out_cubic
from core.cong_thuc import draw_formula
HERE=Path(__file__).resolve().parents[1]
F=str(e.ROOT/'assets/fonts/BeVietnamPro-ExtraBold.ttf')
FI=str(e.ROOT/'assets/fonts/Inter-Bold.otf')
INK='10283e'; MINT='66f5d4'; ICE='e5f6ff'; SUN='ffd47e'; RED='ff6765'; SKY='72c6ff'; VIO='cca2ff'
W='f5fbff';CY='56dbff';OR='ff9950';NAV='10233b';DIM='9abed4';LIME='b7f27a';PINK='ff8fc8'
@lru_cache(None)
def rgb(c):return tuple(bytes.fromhex(c))
@lru_cache(None)
def col(c):return tuple((v/255)**2.15 for v in rgb(c))
def E(v):return in_out_cubic(min(1,max(0,v)))
def ramp(v):return max(0,min(1,v))
def tri(v):return abs((v%2)-1)
def mix(a,b,f):
    f=ramp(f);x,y=rgb(a),rgb(b)
    return ''.join('%02x'%int(round(p+(q-p)*f)) for p,q in zip(x,y))
def bitmap(rgb_,alpha):
    return Image.fromarray(np.clip(np.dstack((rgb_,alpha*255)),0,255).astype('uint8'),'RGBA')
@lru_cache(None)
def back(kind):
    y,x=np.mgrid[-1:1:960j,-1:1:540j].astype('f')
    g=np.exp(-1.4*((x+.28)**2+3.4*(y+.31)**2))
    h=np.exp(-2.3*((x-.73)**2+4*(y+.04)**2))
    p=[(10,64,73),(32,58,87),(64,39,70),(68,26,48),(20,58,85)][kind]
    b=np.array([4,12,25])+g[...,None]*p+h[...,None]*(24,20,45)
    b+=np.random.default_rng(42).normal(0,1.45,x.shape)[...,None]
    return bitmap(b,np.ones_like(x))
@lru_cache(None)
def sprite(k):
    y,x=np.mgrid[-1:1:220j,-1:1:220j].astype('f')
    if k=='disc':return bitmap(np.ones((*x.shape,3))*255,np.clip((1-np.sqrt(x*x+y*y))*40,0,1))
    return bitmap(np.ones((*x.shape,3))*255,np.exp(-6*(x*x+y*y)))
SPECIAL='Δερ→⁺⁻≈√½·≠≤≥'
class Stage:
    def __init__(self,img,u,a=1,zoom=1,dx=0,dy=0):
        self.im=img;self.a=a;self.z=zoom;self.u=u;self.x=dx;self.y=dy
    def pt(self,x,y):return 540+self.x+(x-540)*self.z,788+self.y+(y-788)*self.z
    def pic(self,im,x,y,size,rot=0,a=1,ratio=None,tint='ffffff'):
        w=size*.5*self.z
        self.im.put(e.IMAGE,*self.pt(x,y),w,w*(ratio if ratio else im.height/im.width),col(tint),self.a*a,angle=rot,image=im)
    def halo(self,x,y,r,c=MINT,a=.32):
        self.pic(sprite('fog'),x,y,r*2,a=a,tint=c)
    def dot(self,x,y,r,c,a=1,w=0):
        if r>.1:e.circle(self.im,self.pt(x,y),r*self.z,col(c),w*self.z,a*self.a)
    def ell(self,x,y,rx,ry,c,a=1):
        self.pic(sprite('disc'),x,y,rx*2,a=a,ratio=ry/max(rx,.1),tint=c)
    def path(self,pts,c=ICE,w=4,a=1):
        p=self.pt(*pts[0])
        for q in pts[1:]:
            v=self.pt(*q);e.line(self.im,p,v,col(c),self.z*w,self.a*a);p=v
    def bar(self,x,y,w,h,c,r=12,a=1,rot=0):
        if w>.5 and h>.5:self.im.put(e.RECT,*self.pt(x,y),w*self.z/2,h*self.z/2,col(c),self.a*a,angle=rot,z=min(r,w/2,h/2)*self.z)
    def label(self,txt,x,y,n=40,c=ICE,maxw=800,a=1,font=F):
        if any(ch in txt for ch in SPECIAL):font=FI
        im=e.text(txt,font,n,rgb(c));tw,th=e.size_of(im)
        e.blit(self.im,im,*self.pt(x,y),self.a*a,self.z*min(1,maxw/tw))
    def arrow(self,x,y,X,Y,c=SUN,w=6,a=1,head=24):
        th=atan2(Y-y,X-x)
        self.path([(x,y),(X,Y)],c,w,a)
        for t in [th+.55,th-.55]:self.path([(X,Y),(X-head*cos(t),Y-head*sin(t))],c,w,a)
    def flow(self,x,y,X,Y,c,count=6,speed=1):
        self.arrow(x,y,X,Y,c,5,.55)
        for j in range(count):
            f=(self.u*speed*.41+j/count)%1
            self.dot(x+(X-x)*f,y+(Y-y)*f,6,c)
    def foot(self,msg,c=MINT):
        self.label(msg,540,1138,46,c,820)
    def math(self,tex,n=60,y=1159):
        draw_formula(self.im,tex,540,y,box=(140,y-92,940,y+82),size=n,color='#ffe2a6',alpha=self.a)
    def num(self,num,x,y,c=MINT,n=64):
        self.label(num,x,y,n,c,745)
    def card(self,x,y,w,h,c=NAV,a=.82):
        self.bar(x,y+6,w,h,'02070f',28,.55*a);self.bar(x,y,w,h,c,28,a);self.bar(x,y-h/2+3,w-40,3,W,2,.12*a)
def particles(s,l,t,r,b,c,n=30,speed=1,size=9,seed=0,a=1):
    """Hạt bật qua lại giữa các thành, vị trí là hàm của thời gian."""
    u=s.u;w=r-l;h=b-t
    for j in range(n):
        k=j+seed*31+1
        X=l+size+(w-2*size)*tri(k*.713+u*(.31+(k%6)*.05)*speed)
        Y=t+size+(h-2*size)*tri(k*.347+u*(.53+(k%7)*.07)*speed)
        s.dot(X,Y,size,c,a);s.dot(X-size*.25,Y-size*.3,size*.33,W,.8*a)
def ground(img,u,bgk,k,n,tag):
    s=Stage(img,u)
    s.pic(back(bgk),540,960,1084)
    for i in range(24):
        x=(i*377+u*(5+i%8)+19*sin(i+u*.33))%1160-40
        y=(i*339-8*u+24*cos(i))%2020-50
        s.dot(x,y,1+i%3,ICE,.07+.06*sin(.72*u+i))
    s.bar(540,258,538,54,'0e2033',24,.8)
    s.label(tag,540,258,30,MINT,510)
    x0=540-(n-1)*30
    for j in range(n):
        s.bar(x0+j*60,1490,49,5,MINT if j<k-1 else DIM,2,1 if j<k-1 else .25)
    return s,x0

def arc(s,x,y,rx,ry,lo,hi,c=ICE,w=4,a=1,n=32):
    pts=[(x+rx*cos(t),y+ry*sin(t)) for t in np.linspace(lo,hi,n+1)]
    s.path(pts,c,w,a)


def orb(s,x,y,r,c=CY):
    s.dot(x,y,r,mix(c,INK,.48))
    s.dot(x-0.07*r,y-0.085*r,r*.88,c)
    s.dot(x-.27*r,y-.35*r,r*.24,W,.68)


def tag(s,x,y,t,c=CY,w=304):
    s.bar(x,y,w,69,NAV,18,.92)
    s.label(t,x,y,37,c,w-24)


def animate(img,u,D,k,beats,palette):
    """Mỗi bước có cùng một mốc bắt đầu cho hình, kết quả và lời."""
    j=max(i for i,b in enumerate(beats) if b[0]<=max(0,u))
    bg,x0=ground(img,u,palette,k,6,'KHÍ LÍ TƯỞNG    /    MÔ HÌNH' if beats[j][1] not in ('inside','valley') else 'KHÍ LÍ TƯỞNG    /    TƯ LIỆU')
    w=max(0.5,49*ramp(u/D))
    bg.bar(x0+(k-1)*60-24.5+w/2,1490,w,5,SUN,2)
    at,kind,title,line=beats[j]
    end=beats[j+1][0] if j+1<len(beats) else D
    life=max(.001,end-at)
    q=ramp((u-at)/life)
    fade=E((u-at)/.17) if j else 1.
    s=Stage(img,u)
    s.T=max(0,u-at)
    s.L=life
    s.k=k
    s.D=D
    s.label(title,540,342,58,W,826)
    # Giữ bảng số đứng yên khi vật chuyển động.
    DRAW(s,kind,q)
    pale=Stage(img,u,.3+.7*fade)
    pale.card(540,1128,842,186,'0a192a',.9)
    pale.bar(540,1037,183,5,MINT,2)
    if line.startswith('@'):
        pale.math(line[1:],63,1128)
    else:
        pale.label(line,540,1128,48,SUN if any(t.isdigit() for t in line) else MINT,792)
    return 0.


def pulses(s,y,period,t,height=99,dense=False):
    left,right=186,887
    s.path([(left,y),(right,y)],DIM,4)
    step=.08 if dense else period
    for k in range(int(4/step)+1):
        lag=t%step+k*step
        if lag>4:continue
        x=right-lag*171
        h=height*(.58+.4*sin(k*2.7)**2) if dense else height
        s.path([(x-4,y),(x,y-h),(x+4,y)],SUN,4)
    if dense:s.path([(left,y-height*.43),(right,y-height*.43)],MINT,7)


def DRAW(s,m,q):
    t=s.T
    if m=='ball':
        r=187-14*sin(t*2)
        s.ell(540,695,r,205,RED,.88);s.ell(540,695,r-14,191,NAV)
        particles(s,423,561,655,828,OR,35,1.2)
        for side in (-1,1):
            x=540+side*(r+25)
            s.bar(x,704,70,195,'efb385',34)
            for j in range(4):s.bar(x-side*27,628+j*39,66,31,'ffd1a1',15)
            s.arrow(x+side*41,709,x+side*157,709,SUN,8)
        tag(s,540,957,'Lực tác dụng lên tay',W,513);return
    if m in ('single','length','slow','fast','cloud','gap','wall'):
        many=m in ('cloud','wall')
        period=.5 if m=='fast' else 1.
        # Phần đầu và cuối chu kì ứng với va chạm vách phải.
        clock=.5 if m=='gap' else s.u/period
        x=278+503*tri(2*clock)
        y=617
        s.card(540,y,576,267)
        for k,c in [(253,ICE),(806,SUN)]:s.bar(k,y,18,270,c)
        for j in (490,744):s.bar(529,j,563,12,DIM)
        if many:
            particles(s,268,496,794,737,CY,84,1,7)
            s.flow(817,603,925,603,SUN,3)
            if m=='wall':
                tag(s,533,899,'S là diện tích vách • N là số hạt',W,753);return
        else:
            orb(s,x,y,16,SUN)
            s.halo(806,y,88,OR,.85*max(0,(x-698)/83))
        if m=='length':
            s.arrow(273,539,785,539,SUN,5)
            s.arrow(785,681,273,681,MINT,5)
            tag(s,540,892,'Chiều dài L = 1 m',W,474)
        else:
            pulses(s,931,period,.5 if m=='gap' else s.u,120,many)
            s.label('Thời gian →',775,976,31,DIM)
            if m=='gap':s.bar(716,872,109,127,CY,9,.23)
        return
    if m=='scope':
        for k in range(2):
            y=629+270*k
            pulses(s,y,1/(k+1),s.u,75*(k+1))
            s.label(['2 m/s','4 m/s'][k],278,y-175,41,MINT)
            s.label(['1 s','0,5 s'][k],788,y-175,41,SUN)
        return
    if m in ('bounce','impulse','normal'):
        s.card(540,708,736,492)
        s.bar(794,705,27,425,SUN,10)
        if m=='normal':
            s.arrow(314,875,772,529,ICE,8)
            s.arrow(314,875,772,875,CY,8)
            s.path([(772,875),(772,529)],DIM,4)
            s.label('Vuông góc với vách',518,924,37,CY)
            s.label('Vận tốc',448,648,38)
        else:
            s.arrow(277,597,759,597,OR,9)
            s.arrow(759,824,277,824,CY,9)
            s.label('Tới    +mv',499,531,40,OR)
            s.label('Về    −mv',501,892,40,CY)
            f=(t*.48)%1;orb(s,277+482*(1-tri(f*2)),597 if f<.5 else 824,21,SUN)
        return
    if m in ('twice','four'):
        for k,(label,v,c) in enumerate([('Lần va mỗi giây',2,CY),('Xung lượng mỗi lần',2,SUN),('Lực trung bình',4,MINT)]):
            if k==2 and m=='twice':break
            y=527+k*181
            s.label(label,407,y,39,W)
            s.label('× '+str(v),820,y,52,c)
            w=647*v/4*E(q*3+.22)
            s.bar(531,y+61,651,29,INK)
            s.bar(207+w/2,y+61,w,29,c)
        return
    # Ba trục tương đương. Không gán hệ số 1/3 cho một hạt chạy thẳng.
    for j,(x,y) in enumerate([(819,738),(539,452),(321,908)]):
        c=(SUN,CY,MINT)[j]
        s.arrow(540,738,x,y,c,8)
        s.label('xyz'[j],x+39,y-12,48,c)
        f=.1+.76*tri(t*.83+j*.47)
        orb(s,540+(x-540)*f,738+(y-738)*f,14,c)
    orb(s,540,738,24,W)
