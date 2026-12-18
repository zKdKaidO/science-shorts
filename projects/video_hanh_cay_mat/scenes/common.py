
"""Hoạt hình khoa học. Hình và số đo được tính từ thời gian cảnh."""
from math import pi, sin, cos, sqrt, atan2, tau
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from core import engine as e
from core.the_chu import phu_de,phu_de_in
from core.hoat_hinh import in_out_cubic
HERE=Path(__file__).resolve().parents[1]
F=str(e.ROOT/'assets/fonts/BeVietnamPro-ExtraBold.ttf')
INK='10283e'; MINT='66f5d4'; ICE='e5f6ff'; SUN='ffd47e'; RED='ff6765'; SKY='72c6ff'; VIO='cca2ff'
@lru_cache(None)
def rgb(c):return tuple(bytes.fromhex(c))
@lru_cache(None)
def col(c):return tuple((v/255)**2.15 for v in rgb(c))
def E(v):return in_out_cubic(min(1,max(0,v)))
def ramp(v):return max(0,min(1,v))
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
from core.cong_thuc import draw_formula
from math import exp
W='f5fbff';CY='56dbff';OR='ff9950';NAV='10233b';DIM='9abed4'
@lru_cache(None)
def sprite(k):
    y,x=np.mgrid[-1:1:220j,-1:1:220j].astype('f')
    return bitmap(np.ones((*x.shape,3))*255,np.exp(-6*(x*x+y*y)))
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
    def path(self,pts,c=ICE,w=4,a=1):
        p=self.pt(*pts[0])
        for q in pts[1:]:
            v=self.pt(*q);e.line(self.im,p,v,col(c),self.z*w,self.a*a);p=v
    def bar(self,x,y,w,h,c,r=12,a=1,rot=0):
        self.im.put(e.RECT,*self.pt(x,y),w*self.z/2,h*self.z/2,col(c),self.a*a,angle=rot,z=r*self.z)
    def label(self,txt,x,y,n=40,c=ICE,maxw=800,a=1,font=F):
        if any(ch in txt for ch in 'Δ×→≈⁺⁻−₂₁₀₃↔↓↑₄α°θλ∝÷∥'):font=str(e.ROOT/'assets/fonts/Inter-Bold.otf')
        im=e.text(txt,font,n,rgb(c));tw,th=e.size_of(im)
        e.blit(self.im,im,*self.pt(x,y),self.a*a,self.z*min(1,maxw/tw))
    def arrow(self,x,y,X,Y,c=SUN,w=6,a=1):
        th=atan2(Y-y,X-x)
        self.path([(x,y),(X,Y)],c,w,a)
        for t in [th+.55,th-.55]:self.path([(X,Y),(X-24*cos(t),Y-24*sin(t))],c,w,a)
    def oval(self,x,y,w,h,c,a=1):
        self.pic(asset("oval"),x,y,w*2,a=a,ratio=h/w,tint=c)
    def flow(self,x,y,X,Y,c,count=6,speed=1):
        self.arrow(x,y,X,Y,c,5,.55)
        for j in range(count):
            f=(self.u*speed*.41+j/count)%1
            self.dot(x+(X-x)*f,y+(Y-y)*f,6,c)
    def foot(self,msg,c=MINT):
        self.label(msg,540,1138,46,c,788)
    def math(self,tex,n=60):
        draw_formula(self.im,tex,540,1159,box=(140,1067,940,1241),size=n,color='#ffe2a6',alpha=self.a)
    def item(self,name,x,y,w,rot=0,a=1):
        self.pic(asset(name),x,y,w,rot,a)
    def num(self,num,x,y,c=MINT,n=64):
        self.label(num,x,y,n,c,745)
def ground(img,u,episode,k):
    s=Stage(img,u)
    s.pic(back([1,0,3,0,2,3,4,1,2,4][episode-1]),540,960,1084)
    for i in range(24):
        x=(i*377+u*(5+i%8)+19*sin(i+u*.33))%1160-40
        y=(i*339-8*u+24*cos(i))%2020-50
        s.dot(x,y,1+i%3,ICE,.07+.06*sin(.72*u+i))
    s.bar(540,245,404,48,'0e2033',24,.8)
    s.label('KHOA HỌC QUANH TA',540,245,24,MINT,377)
    for j in range(6):
        s.bar(340+j*80,1490,65,5,MINT if j<k-1 else DIM,2,1 if j<k-1 else .25)
    return s
def play(img,u,D,episode,k,shots):
    bg=ground(img,u,episode,k)
    bg.bar(340+(k-1)*80,1490,max(.1,65*u/D),5,SUN,2)
    for j,(at,kind,txt) in enumerate(shots):
        end=shots[j+1][0] if j+1<len(shots) else D
        if u<at-.19 or u>end+.19: continue
        q=ramp((u-at)/max(.01,end-at))
        a=(E((u-at+.19)/.38) if j else 1)*(1-E((u-end+.19)/.38) if j+1<len(shots) else 1)
        head=Stage(img,u,max(0,2*a-1))
        head.label(txt,540,340,61,W,844)
        scene=Stage(img,u,E((a-.34)/.66),.945+.083*E(q) if (k+j)%2 else 1.014-.062*E(q),5*sin(u*.51),18*(1-a))
        scene.d=end-at
        DRAW[kind](scene,int(kind.lstrip('abcdefghijklmnopqrstuvwxyz')),q)
    return 0.
@lru_cache(None)
def asset(name):
    # Các lớp minh hoạ được vẽ một lần ở độ phân giải cao.
    im=Image.new('RGBA',(1000,1000));d=ImageDraw.Draw(im)
    d.ellipse((2,2,998,998),fill='white')
    return im

@lru_cache(6)
def photo(name,box=None):
    from PIL import ImageOps
    with Image.open(HERE/'assets'/name) as im:
        im=ImageOps.exif_transpose(im)
        if box:im=im.crop(box)
        im.thumbnail((1440,1440),Image.Resampling.LANCZOS)
        return im.convert('RGBA')

def cite(s,msg,y=1035):
    s.label(msg,540,y,27,DIM,800)
def arc(s,x,y,a,b,c,w=5,lo=0,hi=tau,alpha=1,n=56):
    s.path([(x+a*cos(lo+(hi-lo)*i/n),y+b*sin(lo+(hi-lo)*i/n)) for i in range(n+1)],c,w,alpha)
def orb(s,x,y,r,c,lit=1):
    s.dot(x,y,r,c)
    s.dot(x+r*.085,y+r*.095,r*.91,'101225',.15*lit)
    s.dot(x-r*.25,y-r*.25,r*.65,W,.11*lit)
    s.dot(x-r*.35,y-r*.42,r*.21,W,.58*lit)
def pin(s,x,y,tx,ty,label,c=SUN):
    s.path([(x,y),(tx,ty+30)],c,3)
    s.dot(x,y,8,c)
    s.label(label,tx,ty,36,c,332)
def wave(s,x,y,w,c,amp=14):
    s.path([(x+v*w/64,y+amp*sin(v*.24+s.u*2)) for v in range(65)],c,6)
def pair(s,a,b):
    for x,t,c in [(335,a,CY),(745,b,SUN)]:s.label(t,x,493,39,c,380)
def mark(s,x,y,text,c=MINT,n=40):
    s.bar(x,y,315,74,NAV,29,.95);s.label(text,x,y,n,c,290)


def onion(s,n,q):
    u=s.u
    def bulb(x,y,r):
        for j in range(7):
            a=j/7
            s.oval(x,y,r*(1-a*.9),r*(.96-a*.85),'ab477c')
            s.oval(x,y,r*(.962-a*.9),r*(.927-a*.85),'ffd5ee')
        for j in range(6):s.path([(x+j*6-18,y+r*.88),(x+18*(j-3),y+r*1.1)],SUN,4)
        s.path([(x-22,y-r*.83),(x-30,y-r*1.27),(x+4,y-r*.83),(x+19,y-r*1.39)],'92c138',13)
    def eye(x,y,r,tear):
        s.halo(x,y,1.6*r,VIO,.25)
        s.oval(x,y,r,r*.48,'ef9e88');s.oval(x,y,r*.95,r*.414,ICE)
        orb(s,x,y,r*.39,'36a3b6')
        s.dot(x,y,r*.235,'051928');s.dot(x-.131*r,y-.131*r,r*.085,W)
        arc(s,x,y,r,r*.48,INK,10,pi,tau)
        if tear:
            for j in (0,1):
                f=(u*.42+.45*j)%1
                s.oval(x+r*(.46+j*.08),y+r*.29+f*116,14,17+9*f,CY,1-f*.6)
    if n in (0,1,7,10,11):
        s.bar(331,933,379,29,'bd7c58',14)
        bulb(315,775,133)
        eye(760,589,156,n!=0 or q>.4)
        if n<2:
            y=520+E(q*2)*211
            s.bar(342,y,259,70,'b2d9e6',15);s.bar(516,y-14,129,36,'8f593d',16)
            s.bar(341,y+32,248,6,W,3)
        if n>0:
            for j in range(28):
                f=(u*.19+j*.232)%1
                X=370+f*350;Y=761-f*165+34*sin(8*f+j)
                if n==10 and q<.48:X=345-181*f;Y=751-f*281+26*sin(j+f*5)
                s.dot(X,Y,6+j%6,SUN,.9-f*.45)
        s.foot('Hơi hành đi theo luồng khí' if n>=7 else 'Nhát dao và giọt nước mắt')
    elif n in (2,3,4,5,6):
        for i in range(3):
            for j in range(3):
                x=284+255*i+19*(j%2);y=559+178*j
                f=0 if n<4 else E(q*2) if n==4 else 1
                s.bar(x,y,247,168,'993b76',39)
                s.bar(x,y,233,154,'541e53',35)
                s.oval(x-45,y,61,48,'d7459b',.58*(1-f))
                for a in range(3):
                    orb(s,x-56+28*sin(a*5+u*.91)+f*66,y+26*cos(a*9+u),11,SUN)
                s.dot(x+68-f*59,y+8*sin(u+i*j),23,MINT)
                s.dot(x+54-f*59,y+7*sin(u+i*j),10,'541e53')
        if n==4:
            yy=467+543*q;s.path([(514,455),(514,yy)],OR,11)
            s.bar(514,yy,65,159,ICE,11,rot=.17)
        if n in (5,6):
            s.bar(540,765,673,260,NAV,42,.98)
            s.dot(353,759,69,MINT if n==5 else VIO)
            s.dot(413,758,31,NAV)
            orb(s,440+58*sin(s.u*2),758,24,SUN)
            s.arrow(535,770,662,770,W)
            for j in range(3):orb(s,724+j*40,744+27*sin(j+u),21,OR if n==5 else SUN)
            s.label('Enzyme thứ nhất' if n==5 else 'Enzyme thứ hai',540,685,30,ICE)
        s.foot(['Tế bào hành','Enzyme và chất chứa lưu huỳnh','Các ngăn bị phá vỡ','Chất trung gian','Chất gây cay dễ bay hơi'][n-2])
    else:
        eye(540,724,317,n==9)
        if n==8:
            for j in range(13):
                f=(u*.35+j/13)%1;s.dot(310+460*j/13,458+182*f,9,SUN,1-f*.4)
            s.path([(417,844),(380,921),(546,963),(718,944)],SUN,7)
        else:
            for j in range(5):s.oval(734+j*15,548+18*sin(j),26,48,'ec99ac')
            s.flow(735,574,620,674,CY)
        s.foot('Đầu dây thần kinh cảm giác' if n==8 else 'Pha loãng • cuốn bớt chất kích thích')

DRAW={'onion0':onion, 'onion1':onion, 'onion2':onion, 'onion3':onion, 'onion4':onion, 'onion5':onion, 'onion6':onion, 'onion7':onion, 'onion8':onion, 'onion9':onion, 'onion10':onion, 'onion11':onion}
