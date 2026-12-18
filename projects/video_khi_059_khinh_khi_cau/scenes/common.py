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


@lru_cache(None)
def photo(name):
    from PIL import ImageOps
    with Image.open(HERE/'assets'/name) as src:
        img=ImageOps.exif_transpose(src).convert('RGBA')
    img.thumbnail((1710,1190),Image.Resampling.LANCZOS)
    return img


def balloon(s,x,y,r,t,open_mouth=False):
    # Các múi theo cùng một biên dạng, phần đáy chừa miệng túi.
    for j in range(78):
        f=j/77
        half=r*sqrt(max(0,1-(2*f-1)**2)) if f<.64 else r*(.969-1.96*(f-.64))
        if half<=1:continue
        Y=y+(f-.5)*2.17*r
        for h,c in [(1,'cc463a'),(.84,'ff9c39'),(.59,'ffdb78'),(.30,'ec5941')]:
            s.bar(x,Y,half*h*2,r*.038,c,1)
    b=y+1.08*r
    s.ell(x,b,r*.272,r*.076,INK)
    for side in (-1,1):s.path([(x+side*r*.24,b),(x+side*r*.17,b+r*.39)],ICE,4)
    s.bar(x,b+r*.43,r*.46,r*.28,'975537')
    s.bar(x,b+r*.32,r*.5,r*.054,SUN)
    s.halo(x,b,80,OR,.75)
    if open_mouth:s.flow(x,b-37,x,b+36,CY,3)
    else:s.ell(x,b-9,9,25+7*sin(9*t),SUN)


def DRAW(s,m,q):
    t=s.T
    if m in ('inside','valley'):
        a=m=='inside'
        im=photo('inside.jpg' if a else 'valley.jpg')
        s.pic(im,540,674,(631 if a else 751)*(1+.04*E(q)))
        s.label('Ảnh minh họa • Christina Rutz / CC BY 2.0' if a else 'Ảnh minh họa • Daniela Cuevas / CC0',540,971,30,ICE,811)
        return
    if m=='leak':
        r=166-70*E(q)
        s.ell(540,652,r,r*1.19,RED)
        s.ell(487,600,r*.22,r*.31,ICE,.45)
        s.bar(540,660+r*1.13,52,34,RED)
        s.flow(540,666+r*1.13,540,976,CY,4)
        return
    if m in ('throat','expand','lift','net','up'):
        y=633-47*E(q) if m=='up' else 636+6*sin(t)
        balloon(s,540,y,185,t,m in ('throat','expand'))
        if m in ('throat','expand'):
            s.arrow(267,866,481,840,SUN,5)
            s.label('Cửa mở',257,806,37,ICE)
            if m=='expand':s.flow(565,809,737,914,CY,5)
        else:
            s.arrow(245,816,245,505,MINT,12)
            s.arrow(824,516,824,810 if m!='up' else 724,OR,12)
            s.label('Lực đẩy',243,454,38,MINT)
            s.label('Trọng lực' if m=='up' else 'Khí nóng',808,871,37,OR)
        return
    if m in ('load','payload','total'):
        s.label('Khối lượng có thể cân bằng',540,495,44)
        s.label('400 kg',540,600,75,SUN)
        s.bar(540,737,720,105,MINT,16)
        if m!='total':
            w=450*E(q*2) if m=='load' else 450
            s.bar(180+w/2,737,w,105,OR,16)
            if m=='payload':
                s.label('250 kg',404,737,44,INK);s.label('150 kg',761,737,44,INK)
                s.label('Phần phải mang',406,860,38,OR)
                s.label('Còn lại',770,860,38,MINT)
            else:s.label('Chưa trừ vỏ, giỏ và thiết bị',540,898,40)
        else:s.label('2 000 m³',540,737,47,NAV)
        return
    for j in range(1 if m in ('cube','cool') else 2):
        x=540 if m in ('cube','cool') else 323+434*j
        c=OR if j else CY
        s.label('Trong túi' if j else 'Ngoài trời',x,476,41,c)
        s.bar(x,704,300,300,c,8,.14)
        s.path([(x-150,554),(x+150,554),(x+150,854),(x-150,854),(x-150,554)],c,5)
        particles(s,x-135,565,x+135,843,c,25 if j else 30,1.1 if j else 1,11,seed=j)
        if m in ('temp','ratio','inverse'):v='360 K' if j else '300 K'
        elif m in ('compare','cube'):v='1 m³'
        else:v='1,0 kg' if j else '1,2 kg'
        tag(s,x,930,v,c,296)
