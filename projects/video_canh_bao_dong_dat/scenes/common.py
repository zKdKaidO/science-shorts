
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
        scene=Stage(img,u,a,.945+.083*E(q) if (k+j)%2 else 1.014-.062*E(q),5*sin(u*.51),18*(1-a))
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


def quake(s,n,q):
    u=s.u
    def phone(x,y,f):
        x+=7*f*sin(43*u)
        s.bar(x,y,270,474,'bccad6',47);s.bar(x,y,254,459,'0b1526',41)
        s.bar(x,y,226,418,'172e47',32);s.bar(x,y-193,91,17,'08101e',9)
        s.halo(x,y-20,160,RED,f*.56)
        for j in range(3):arc(s,x,y-39,49+24*j,49+24*j,OR,4,alpha=f*(.62+.28*sin(u*6-j)))
        s.label('!',x,y-40,90,SUN,80,f)
        s.label('ĐỘNG ĐẤT',x,y+111,32,ICE,210,f)
    if n<2:
        p=E((q-.46)*3) if n==0 else 1
        phone(344,752,1)
        x=735+90*p*sin(u*3.2);y=740+14*p*cos(6.4*u)
        s.path([(735,483),(x,y)],ICE,6)
        s.halo(x,y+91,180,SUN,.42);s.dot(x,y+76,41,SUN)
        for j in range(24):s.bar(x,y+j*3,92+j*6,7,OR,3)
        s.foot('Cảnh báo sớm' if n==0 else 'Động đất đã bắt đầu')
    elif n in (2,3,6,7):
        f=E(q*2.3)
        s.bar(540,823,808,365,'3b394b',27)
        for j in range(5):
            for k in (-1,1):
                s.bar(540+k*200,693+61*j+k*23*f,382,50,['624258','80555a','54364a','76494a','973e41'][j],6)
        for j in range(8):
            h=45+j*35%144;x=641+36*j;s.bar(x,640-h/2,30,h,ICE,4)
        s.dot(536,831,17,OR)
        for j in range(4):
            f=(q*1.65+j*.25)%1;arc(s,536,831,371*f,224*f,SUN,5,alpha=1-f)
        s.label('Nguồn',398,895,35,W)
        if n>=6:
            for x in (281,530,846):
                s.bar(x,606,11,80,CY);s.dot(x,563,11,CY)
            s.flow(530,556,702,470,CY,3);s.flow(702,470,846,556,CY,3)
        s.foot(['Hai khối đá trượt tương đối','Sóng lan từ nơi trượt','Trạm đo gửi dữ liệu','Tín hiệu điện tử đi nhanh hơn'][[2,3,6,7].index(n)])
    elif n in (4,5):
        useS=n==5
        for i in range(2):
            x=160;y=568+i*340;c=CY if i==0 else OR
            s.label(['P  •  Nén và giãn','S  •  Dao động ngang'][i],540,y-111,42,c)
            z=(u*.35)%1;f=(z*(1 if i==0 else .57))
            for j in range(55):
                a=j/54;d=(a-f);val=sin(d*23)*exp(-18*d*d)
                xx=x+756*a+(0 if i else 27*val);yy=y+(57*val if i else 0)
                s.bar(xx,yy,6,76 if not i else 27,c,3,.95 if i==int(useS) else .62)
            if i:s.arrow(540,y+56,540,y-44,SUN,5)
            else:s.arrow(445,y,627,y,SUN,5)
        s.foot('P đến trước • S đến sau')
    elif n in (8,9):
        near=n==9;sec=5 if near else 20
        s.label('Ví dụ giả định',540,456,34,DIM)
        time=E(q*1.38)*max(sec,8)
        for j,(msg,d,c) in enumerate([('Rung mạnh',sec,OR),('Cảnh báo',8,CY)]):
            y=620+j*210;s.label(msg,340,y-63,43,c);s.label(str(d)+' s',820,y-63,50,c)
            s.bar(540,y,704,48,NAV,20)
            w=max(4,min(time,d)*35);s.bar(188+w/2,y,w,43,c,16)
        s.label(f'{sec} s − 8 s = '+('−3 s' if near else '12 s'),540,989,67,W)
        s.foot('Tin muộn 3 giây' if near else 'Báo trước 12 giây',OR if near else CY)
    else:
        s.bar(540,846,820,18,DIM,7)
        for j in range(18):s.bar(146+46*j,872,14,39,DIM)
        for j in range(8):s.bar(175+j*99,680-13*(j%4),65,284+26*(j%4),DIM,4,.25)
        f=1-(1-q)**2;x=282+407*f
        s.bar(x,743,443,146,ICE,56);s.bar(x,769,439,26,RED,9)
        for j in range(6):s.bar(x-159+j*64,718,43,42,NAV,9)
        for j in (-1,1):
            s.dot(x+j*126,819,28,INK);s.dot(x+j*126,819,15,ICE)
        s.label('Thời gian phản ứng',540,474,43,SUN)
        s.foot('Dữ liệu nhiều hơn • thời gian ít hơn' if n==10 else 'Có thể tự động giảm tốc')

DRAW={'quake0':quake, 'quake1':quake, 'quake2':quake, 'quake3':quake, 'quake4':quake, 'quake5':quake, 'quake6':quake, 'quake7':quake, 'quake8':quake, 'quake9':quake, 'quake10':quake, 'quake11':quake}
