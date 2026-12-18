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

def piston(s,x,h,w,c,speed=1,lock=False,heat=False,y=969,top=452,n=32,cool=False):
    v=y-h;r=w/2
    s.halo(x,y-h/2,max(w,h)*.8,c,.2)
    s.bar(x,(y+top)/2,w,y-top+40,'6ca3ba',16,.17)
    s.bar(x,v+h/2,w-30,h,c,8,.14)
    particles(s,x-r+16,v+26,x+r-16,y-12,c,n,speed)
    for i in [-1,1]:
        s.bar(x+i*r,(y+top)/2,19,y-top+30,DIM,7)
        s.bar(x+i*r-4,(y+top)/2,6,y-top+20,W,3)
    s.bar(x,y+9,w+37,23,ICE,6)
    s.bar(x,(v+top)/2,32,max(1,v-top),DIM,4);s.bar(x-6,(v+top)/2,9,max(1,v-top),W)
    s.bar(x,top,w*.65,36,'ffb960')
    s.bar(x,v,w-14,47,ICE,8);s.bar(x,v-1,w-15,22,'547b92',6)
    if lock:
        for j in [-1,1]:
            s.bar(x+j*(r-8),v,67,24,RED,5);s.dot(x+j*r,v,7,NAV)
    if heat:
        s.halo(x,y+12,145,OR,.75);s.bar(x,y+39,w*.82,16,RED)
        for i in range(-2,3):s.arrow(x+i*w/7,y+58,x+i*w/7,y-7,OR,4)
    if cool:
        for i in [-1,1]:s.flow(x+i*(r+20),v+h/2,x+i*(r+150),v+h/2,CY,4)

def zmodel(x):
    # Đường định tính, không phải phương trình cho một khí hay số liệu thực nghiệm.
    return 1-.29*x+.45*x*x


def DRAW(s,m,q):
    t=s.T
    if m in ('line','dip','high','band','ok','no','varied'):
        x0,y0,w=220,795,643
        slope=3950 if m in ('band','ok','no') else 1520
        y1=735
        def loc(x,z):return x0+w*x,y1-(z-1)*slope
        if m in ('band','ok','no','varied'):
            s.bar(x0+w/2,y1,w,slope*.04,MINT,2,.19)
            for a in [-.02,.02]:
                y=loc(0,1+a)[1]
                s.path([(x0,y),(x0+w,y)],MINT,3,.7)
                if slope>2000:s.label('1,02' if a>0 else '0,98',164,y,29,MINT)
        s.arrow(x0,928,902,928,ICE,4)
        s.arrow(x0,928,x0,464,ICE,5)
        s.label('Z',219,422,42,CY);s.label('Áp suất tăng',737,970,34,ICE)
        s.label('1',166,y1,34,SUN)
        s.path([loc(0,1),loc(1,1)],SUN,5)
        s.label('Đồ thị định tính',621,429,34,DIM)
        if m in ('dip','high','varied'):
            limit=.47*E(q*1.7) if m=='dip' else (.47+.53*E(q*1.7) if m=='high' else 1)
            pts=[loc(x,zmodel(x)) for x in np.linspace(0,limit,81)]
            s.path(pts,CY,8);s.dot(*pts[-1],14,CY)
            if m=='varied':s.path([loc(x,1+.11*x*x+.03*x) for x in np.linspace(0,1,80)],VIO,6)
        elif m in ('ok','no'):
            z=.99 if m=='ok' else .97
            xy=loc(.61,z)
            s.path([loc(.61,1),xy],ICE,4)
            s.dot(*xy,16,MINT if m=='ok' else RED)
            tag(s,526,548,'Z = 0,99' if m=='ok' else 'Z = 0,97',MINT if m=='ok' else RED,340)
        return
    if m in ('discrepancy','check','compare','compress','model','z'):
        h=390-211*E(q) if m=='compress' else 234
        piston(s,340,h,322,CY,1.2,y=915,top=478,n=29)
        for j,(txt,c) in enumerate([('Áp suất đo',MINT),('Áp suất lí tưởng',SUN)]):
            y=548+j*248
            s.label(txt,748,y,37,c,358)
            s.card(748,y+91,339,109)
            if m=='check':val=['Kiểm tra V','Kiểm tra T'][j]
            elif m=='model':val=['p','nRT / V'][j]
            else:val=['97 kPa','100 kPa'][j] if m!='compress' else ('p tăng' if not j else 'V giảm')
            s.label(val,748,y+91,42,c,311)
        s.label('Số minh họa' if m!='compress' else 'Giữ T, n không đổi',539,980,31,DIM)
        return
    if m=='phase':
        s.card(540,708,705,492)
        particles(s,231,505,853,721,CY,30,.7,10)
        s.bar(540,834,643,199,CY,13,.28)
        for j in range(7):
            for i in range(21):orb(s,242+i*29+sin(t*3+j+i)*3,759+j*26+cos(t*4+i)*4,11,CY)
        s.label('Khí',540,480,32);s.label('Lỏng',540,981,32);return
    if m in ('sparse','point','ideal','crowd'):
        n=42 if m=='crowd' else (18 if m=='ideal' else 2)
        s.card(540,693,772,513)
        if n==2:
            for j,x in enumerate((297,785)):
                orb(s,x+36*sin(t+j),676,12 if m=='point' else 56,CY)
            s.arrow(357,828,738,828,SUN,4)
            s.label('Khoảng cách giữa hai hạt',540,903,39)
        else:particles(s,183,488,894,923,CY,n,.37,27 if m=='crowd' else 7)
        return
    gap=153+24*cos(t*2)
    if m=='repel':
        gap=103+57*tri(t*.87)
        for h in (-1,1):
            x=540+h*gap
            orb(s,x,686,99,CY)
            s.arrow(x,686,x+168*h,686,SUN,9)
        tag(s,540,935,'Lực đẩy',SUN)
    else:
        s.bar(859,695,21,443,ICE)
        for a,b in [(302,575),(282,746),(381,845)]:orb(s,a,b,48,CY)
        x=516+260*E(q)
        orb(s,x,691,56,OR)
        s.arrow(x-44,691,x-198,691,MINT,7)
        s.label('Lực hút',540,961,40,MINT)
