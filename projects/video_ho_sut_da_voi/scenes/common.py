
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


def karst(s,n,q):
    u=s.u; t=E(q)
    if n==9:
        s.pic(photo('florida.jpg'),540,728,800+q*33)
        cite(s,'Ảnh tư liệu • Anthony S. Navoy / USGS',1051)
        s.foot('Winter Park, Florida  •  1981')
        return
    f=[0,.98,0,0,.03+.28*t,.31+.34*t,.65+.15*t,.8+.18*t,.98,1,.67,.44][n]
    deep=E((q-.85)*9) if n==8 else (1 if n==1 else 0)
    s.bar(540,657,829,448,'5587a2',36,.45)
    s.dot(806,526,56,SUN,.78)
    for j in range(9):s.oval(213+j*27,528+16*sin(j+u*.31),56,29,'d5f5ff',.78)
    for j in range(6):
        x=214+j*115
        dy=(154*deep if abs(x-540)<126 else 0)+(82*t*exp(-((x-540)/149)**2) if n==10 else 0)
        s.bar(x,616+dy,12,86,'965534',3)
        s.oval(x,575+dy,36,48,'69b66f')
    s.bar(540,869,830,397,'24314a',12)
    for j in range(4):
        for i in range(7):
            x=190+117*i;y=880+j*48
            s.bar(x,y,113,44,['79909c','6d8898','506674'][(j+i)%3],9)
            s.bar(x-15,y-12,66,3,'9babaf',1,.48)
    for i in range(80):
        x=140+i*10
        a=1.8*sin(i*.59)+3*cos(i*.23)
        if n==10:a+=82*t*exp(-((x-540)/149)**2)
        if n in (1,8) and abs(x-540)<126:a+=135*deep
        top=650+a
        s.bar(x,(top+854)/2,11,max(1,854-top),'946244' if n!=10 else 'd2a160',1)
        s.bar(x,top,11,19,'84c663',1)
        for j in range(4):
            y=686+(i*29+j*72)%160
            if y>top+9:s.dot(x,y,2+i%4,'fac683',.6)
    if n==0:
        s.label('Đất phủ',540,753,46,W)
        s.foot('Tình huống giả định')
        return
    if n in (2,3,4,5,8):
        for i in range(32):
            y=562+((u*.53+i*.321)%1)*261
            x=196+680*((i*1.618)%1)
            s.path([(x,y),(x-4,y+11)],CY,4,.95)
    if n==11:
        s.bar(540,905,720,75,'8cb9ce',24)
        s.path([(536,867),(510,907),(549,912),(536,946)],NAV,11)
        for j in range(12):s.dot(534+sin(j+u)*33,881-(u*73+j*9)%142,8,CY)
        s.foot('Ống vỡ cũng có thể cuốn trôi đất');return
    s.path([(547,851),(512,893),(568,949),(525,1044)],INK,10+41*f)
    s.oval(540,955,13+194*f,18+68*f,'0a1828')
    if n in (1,6,7,8,10):
        r=53+126*f
        s.oval(540,870,r,39+155*f,'0a1828')
        s.bar(540,901,212,143,'0a1828',35)
        if deep>.001:s.bar(540,766,242,235*deep,'0a1828',13)
        for i in range(23):
            p=(u*.41+i*.14)%1
            s.dot(540+89*sin(i*4.71),744+223*p,5+i%6,'c49159',.93)
    if n==1:
        s.foot('Tình huống giả định')
        return
    if n in (2,3,4,5):
        s.flow(540,687,543,856,CY)
        s.label('Đất',247,743,36,W)
        s.label('Đá vôi',250,937,36,W)
    s.foot({2:'Nước thấm qua lớp đất',3:'CO₂ hòa tan trong nước',4:'Đá vôi hòa tan từng chút',5:'Tua nhanh • khe ngày càng rộng',6:'Đất có độ kết dính',7:'Đất rơi xuống • hốc lan lên',8:'Mái vòm không còn chịu nổi tải',10:'Cát tơi có thể lún từ từ'}[n])
    cite(s,'Mặt cắt mô phỏng • không theo tỉ lệ',1206)

DRAW={'karst0':karst, 'karst1':karst, 'karst2':karst, 'karst3':karst, 'karst4':karst, 'karst5':karst, 'karst6':karst, 'karst7':karst, 'karst8':karst, 'karst9':karst, 'karst10':karst, 'karst11':karst}
