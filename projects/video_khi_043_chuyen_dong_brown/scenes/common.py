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


# Các vị trí lấy mẫu chỉ nối các mốc rời rạc, không phải đường va chạm vi mô.
@lru_cache(None)
def trace(j):
    return np.cumsum(np.random.default_rng(507+j).normal(0,1,(260,2)),axis=0)


def sample(j,t):
    n=min(258,max(0,t*10))
    i=int(n)
    return trace(j)[i]*(1-n+i)+trace(j)[i+1]*(n-i)


def DRAW(s,m,q):
    t=s.T
    if m in ('field','zoom','sample','path','hidden','drift','remove','pair'):
        s.card(540,700,802,542,'040e1c')
        drift=m in ('drift','remove')
        for i in range(140):
            dx,dy=sample(i+50,s.u)
            move=(72*t if m=='drift' else 0)
            x=174+(i*331+dx*3+move)%730
            y=472+(i*241+dy*3)%452
            r=2+i%5
            s.dot(x,y,r,DIM,.45 if m!='field' else .95)
            if i%4==0:s.halo(x,y,23,CY,.4)
        if m in ('path','sample','hidden','field','zoom'):
            # Giữ cùng quỹ đạo khi đổi cách đánh dấu.
            end=6.0 if s.k==6 else min(6,s.u)
            def pos(a):
                dx,dy=sample(1,a)
                return 500+dx*12,678+dy*11
            x,y=pos(end)
            if m in ('sample','path','hidden'):
                pts=[pos(i/10) for i in range(int(end*10)+1)]
                if m!='sample':s.path(pts,MINT,4)
                for j,p in enumerate(pts):s.dot(*p,6 if j%5 else 9,SUN)
            s.halo(x,y,62,SUN,.65)
            s.dot(x,y,10,W)
            s.dot(x,y,42+6*sin(5*t),SUN,4/5,4)
            if m=='zoom':
                s.path([(x+40,y),(704,630)],ICE,3)
                s.dot(737,619,132,INK)
                s.dot(737,619,131,CY,1,4)
                s.halo(737,619,116,SUN,.6)
                for j in range(32):
                    a=j*2.4
                    s.dot(737+10*sqrt(j)*cos(a),619+11*sqrt(j)*sin(a),13,ICE,.79)
            if m=='hidden':tag(s,540,894,'Liên tiếp cách nhau 0,1 s',SUN,550)
        elif m=='pair':
            for j,c in enumerate([SUN,MINT]):
                p=[(490+75*j+38*sin(k*.86+j),690+(1 if j else -1)*k*9+9*cos(k*2)) for k in range(1+int(19*q))]
                s.path(p,c,5)
                s.dot(*p[-1],17,c)
        elif drift:
            if m=='drift':s.arrow(273,510,812,510,SUN,7)
            tag(s,540,867,'Gắn với buồng' if m=='drift' else 'Đã trừ độ trôi',W,462)
        return
    if m in ('cell','light'):
        s.bar(559,778,549,310,CY,36,.16)
        s.bar(559,778,556,18,SKY);s.bar(559,624,554,12,DIM)
        for x in (288,830):s.bar(x,778,15,320,ICE)
        s.bar(559,933,565,20,ICE)
        s.bar(531,501,159,162,DIM,14);s.bar(531,577,196,52,ICE,20)
        s.ell(531,598,80,18,CY)
        particles(s,297,656,818,899,DIM,24,.2,6)
        s.bar(236,768,123,79,INK)
        s.bar(293,768,28,90,SUN)
        s.flow(308,768,810,768,SUN,10)
        if m=='light':
            s.flow(531,765,531,605,CY,4)
            s.halo(531,766,82,SUN,.78);s.dot(531,766,12,W)
        return
    if m=='scale':
        orb(s,358,687,159,SUN);orb(s,751,687,21,CY)
        for x,l in [(358,'Hạt khói'),(751,'Phân tử khí')]:s.label(l,x,912,40)
        s.label('Không theo tỉ lệ',540,476,32,DIM);return
    ball=m=='ball'
    x=540+(0 if ball else 48*E(q*2) if m=='right' else 12*sin(t*2.4))
    y=706+(0 if ball or m=='right' else 13*cos(t*2.6))
    r=168 if ball else 103
    for j in range(36):
        a=j*2.4
        d=r+8+120*tri(j*.24+t*1.6)
        s.dot(x+d*cos(a),y+d*sin(a),5,CY)
    orb(s,x,y,r,ICE if ball else SUN)
    if ball:
        for i in range(5):
            a=-pi/2+i*tau/5
            s.path([(x,y),(x+129*cos(a),y+129*sin(a))],INK,6)
            s.dot(x+129*cos(a),y+129*sin(a),25,INK)
        s.dot(x,y,48,INK)
    elif m!='micro':
        a=0 if m=='right' else 2.1+sin(t)*.4
        s.arrow(x,y,x+210*cos(a),y+210*sin(a),MINT,11)
        for j in (-1,0,1):
            b=a+j*.33
            s.arrow(x-228*cos(b),y-228*sin(b),x-129*cos(b),y-129*sin(b),OR,6)
