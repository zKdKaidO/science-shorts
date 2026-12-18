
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


@lru_cache(5)
def film(k):
    with Image.open(HERE/'build/clip_mars'/f'{k:04d}.jpg') as img:return img.convert('RGBA')
def mars(s,n,q):
    u=s.u
    def drone(x,y,a=1,fast=1):
        def p(x1,y1):return x+x1*a,y+y1*a
        for d in (-1,1):
            for m in (-1,1):
                s.path([p(38*d,22),p(130*d,95+20*m),p(158*d,144+20*m)],INK,11*a)
                s.path([p(38*d,22),p(130*d,95+20*m),p(158*d,144+20*m)],ICE,4*a)
        s.bar(x,y,148*a,101*a,'b97337',11)
        s.bar(*p(0,10),138*a,74*a,'f9bb63',8)
        s.bar(*p(-14,8),43*a,49*a,'fff6bd',7)
        s.dot(*p(38,18),17*a,NAV);s.dot(*p(41,15),7*a,CY)
        s.bar(*p(0,-116),12*a,144*a,ICE)
        for j in range(2):
            yy=-92-51*j;t=u*fast*5*(-1)**j
            s.oval(*p(0,yy),291*a,28*a,CY,.13)
            arc(s,x,y+yy*a,290*a,28*a,ICE,3,alpha=.53)
            for d in (-1,1):s.path([p(0,yy),p(289*d*cos(t),yy+27*d*sin(t))],W if j else SUN,11*a)
        s.bar(*p(0,-195),201*a,19*a,'374967',3)
        for i in range(-4,5):s.bar(*p(i*21,-195),16*a,14*a,'809ac4',2)
    if n in (0,1,10,11):
        if n==0:t=7+37*q;title='Tua nhanh • trích chuyến bay đầu'
        elif n==1:t=18+q*s.d;title='Miệng hố Jezero  •  Sao Hỏa'
        elif n==10:t=7+q*s.d;title='19.04.2021   •   độ cao ≈ 3 m'
        else:t=44-(1-q)*s.d;title='Hạ cánh tự động'
        s.pic(film(1+int(min(46.8,t)*30)),540,741,800)
        s.label(title,540,1128,38,SUN)
        cite(s,'NASA/JPL-Caltech/ASU/MSSS  •  Mastcam-Z',1200)
    elif n in (2,3):
        s.halo(540,754,430,OR,.32);drone(540,722+14*sin(u*1.9),1.02)
        if n==2:mark(s,540,985,'m = 1,8 kg')
        else:
            for x,h,c in [(206,351,CY),(874,133,SUN)]:
                s.arrow(x,625,x,625+h,c,9)
            s.label('Trái Đất',214,512,34,CY);s.label('Sao Hỏa',866,512,34,SUN)
        s.foot('Ingenuity' if n==2 else 'Trọng lượng còn khoảng 38%')
    elif n in (4,5):
        pair(s,'Trái Đất','Sao Hỏa')
        for j,x in enumerate([334,746]):
            c=[CY,SUN][j]
            s.bar(x,751,342,357,c,31,.18)
            s.path([(x-170,575),(x+170,575),(x+170,927),(x-170,927),(x-170,575)],c,4)
            for i in range(1 if j else 100):
                X=x+142*sin(i*1.42+u*(.52+i%7*.021));Y=752+149*cos(i*.47-u*.42)
                s.dot(X,Y,8,c)
            s.label(['100 phần','≈ 1 phần'][j],x,999,45,c)
        s.foot('Mỗi chấm • cùng khối lượng khí')
    elif n in (6,7):
        drone(540,674+13*sin(u),1.04,1.36)
        for x in [263,346,735,817]:s.flow(x,674,x,981,CY,6,1.9)
        s.arrow(540,628,540,432,MINT,9)
        mark(s,540,976,'Khí đi xuống',CY)
        s.foot('Khí đẩy trực thăng lên' if n==6 else 'Khí loãng hơn → lực nâng nhỏ hơn')
        if n==7: cite(s,'Khi cánh quạt và tốc độ quay không đổi',1210)
    else:
        for j in range(2):
            cy=740;R=277;th=.89*u*(-1)**j
            arc(s,540,cy,R,R,ICE,3,alpha=.3)
            for d in (-1,1):
                X=540+d*R*cos(th);Y=cy+d*R*sin(th)
                s.path([(540,cy),(X,Y)],[CY,SUN][j],23)
                s.dot(X,Y,15,W)
                if n==9 and not j:
                    s.dot(540+d*100*cos(th),cy+d*100*sin(th),11,MINT)
                arc(s,540,cy,R,R,[CY,SUN][j],9,th+pi*(d<0)-.65*(-1)**j,th+pi*(d<0))
        orb(s,540,740,45,ICE)
        s.foot('Đường kính mỗi rotor ≈ 1,2 m' if n==8 else 'Cùng góc quay • đầu cánh đi xa hơn')

DRAW={'mars0':mars, 'mars1':mars, 'mars2':mars, 'mars3':mars, 'mars4':mars, 'mars5':mars, 'mars6':mars, 'mars7':mars, 'mars8':mars, 'mars9':mars, 'mars10':mars, 'mars11':mars}
