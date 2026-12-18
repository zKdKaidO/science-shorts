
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


def hydro(s,n,q):
    u=s.u
    def tank(x,c):
        s.bar(x,796,198,372,'73849d',71)
        s.bar(x-10,786,163,349,'b9cddd',57)
        s.bar(x-51,784,24,312,W,10,.67)
        s.bar(x,585,89,76,NAV,14)
        s.bar(x,555,106,24,c,8)
        s.bar(x,778,182,113,NAV,11)
        s.label('H₂',x,778,67,ICE)
    def molecule(x,y,t,r=30):
        a=.78*u+x*.1
        if t==0:
            orb(s,x,y,r*1.36,RED)
            for d in (-1,1):orb(s,x+r*1.65*cos(a+d*.91),y+r*1.65*sin(a+d*.91),.85*r,ICE)
        else:
            for d in (-1,1):orb(s,x+d*r*.85*cos(a),y+d*r*.85*sin(a),r,W if t==1 else RED)
    def cell(x,y,w=1):
        s.bar(x,y,540*w,356*w,'77d9ec',32,.26)
        s.bar(x,y,40*w,351*w,'99cbda',14)
        for d in (-1,1):
            c=RED if d<0 else CY
            s.bar(x+d*205*w,y,27*w,298*w,c,9)
            for j in range(10):
                f=(u*.42+j*.1)%1
                s.dot(x+d*(112+51*sin(j*47+f))*w,y+(128-257*f)*w,8*w,c,1-.45*f,3)
            s.label('O₂' if d<0 else 'H₂',x+d*127*w,y-237*w,49,c)
    if n in (0,1,11):
        for x,c in [(313,MINT),(767,OR)]:
            tank(x,c);molecule(x,471,1,34)
        if n==1:s.label('=',540,789,92,SUN)
        if n==11:
            s.label('Điện gió',310,1038,37,MINT);s.label('Điện than',766,1038,37,OR)
        s.foot('Cùng phân tử H₂' if n<11 else 'Khác dấu chân carbon')
    elif n==2:
        cell(540,805,1.13)
        s.flow(150,815,274,815,W)
        s.label('H₂O',212,747,35)
        s.foot('Nước + điện → hai dòng khí')
    elif n==3:
        for i in (0,1):
            molecule(262,637+193*i,0,39)
            molecule(613,637+193*i,1,29)
        s.arrow(390,733,471,733,SUN)
        molecule(832,734,2,43)
        s.label('+',729,732,55,SUN)
        s.label('Nước',260,485,41,ICE);s.label('Sản phẩm',728,485,41,MINT)
        s.foot('2H₂O  →  2H₂  +  O₂')
    elif n in (4,5):
        cell(540,812,1.03)
        s.path([(329,674),(329,473),(749,473),(749,674)],SUN,7)
        s.bar(540,472,205,59,INK,14);s.label('+    Nguồn    −',540,471,28,SUN,180)
        for j in range(7):
            x=331+418*((u*.32+j/7)%1)
            if abs(x-540)>93:s.dot(x,472,8,SUN)
        for j in range(3):
            y=735+j*79;s.flow(394,y,691,y,MINT,4,.82)
        s.label('H⁺',540,686,39,W)
        s.label('e⁻',251,486,39,SUN)
        s.foot('Electron theo mạch ngoài' if n==4 else 'Proton đi qua màng PEM')
    elif n in (6,7):
        if n==6:
            s.bar(308,777,18,353,W,5)
            for i in range(3):
                th=tau*i/3+u*.85
                s.path([(308,600),(308+141*cos(th),600+141*sin(th))],ICE,18)
            orb(s,308,600,23,MINT)
        else:
            for j in range(3):
                x=214+j*88;s.bar(x,791,77,298,'895857',9)
                for i in range(7):
                    f=(u*.25+i/7)%1
                    s.dot(x+35*sin(f*3),625-f*187,20+f*33,DIM,(1-f)*.74)
        s.flow(415,797,567,797,SUN,4)
        cell(748,778,.62)
        s.label('Gió' if n==6 else 'Than',310,1017,42,MINT if n==6 else OR)
        s.foot('Bọt khí giống nhau • nguồn điện khác')
    elif n in (8,9):
        s.label('Ví dụ giả định • mỗi kg H₂',540,479,36,DIM)
        for i,x in enumerate((339,732)):
            c=MINT if not i else OR
            a=1 if i==0 or n==8 else 5;h=(.07+.93*E(q*2))*64*a
            s.bar(x,965-h/2,200,h,c,14)
            s.label('1×' if a==1 else '5×',x,908-h,58,c)
            s.label('Cơ sở A' if not i else 'Cơ sở B',x,1025,39)
        s.foot('Điện tiêu thụ bằng nhau' if n==8 else 'Chỉ tính phát thải từ điện')
    else:
        s.label('Nguồn điện',359,465,37,SUN)
        s.label('Nhu cầu',729,465,37,MINT)
        s.bar(540,745,792,444,NAV,38)
        for j in range(24):
            h=30+318*max(0,sin((j-6)*pi/13))
            s.bar(193+30*j,933-h/2,21,h,SUN,6,.85)
        s.path([(187,711),(896,711)],MINT,6)
        x=193+q*690;s.path([(x,544),(x,935)],W,3);s.dot(x,711,11,W)
        for x,t in [(221,'0 h'),(555,'12 h'),(878,'24 h')]:s.label(t,x,1018,32)
        s.foot('Ví dụ về cung và cầu theo giờ')

DRAW={'hydro0':hydro, 'hydro1':hydro, 'hydro2':hydro, 'hydro3':hydro, 'hydro4':hydro, 'hydro5':hydro, 'hydro6':hydro, 'hydro7':hydro, 'hydro8':hydro, 'hydro9':hydro, 'hydro10':hydro, 'hydro11':hydro}
