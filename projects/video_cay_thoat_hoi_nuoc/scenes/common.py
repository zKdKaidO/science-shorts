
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


def leaf(s,n,q):
    u=s.u
    def shoot(x,y,a=1):
        s.path([(x,y),(x-6,y-201),(x+40,y-305)],'95d56e',12)
        for j in range(6):
            sg=(-1)**j;X=x+sg*68;Y=y-j*43-88
            s.path([(x,Y+32),(X,Y)],MINT,6)
            s.oval(X,Y,69,38,'38a862' if j%3 else '77cb59')
            s.path([(x,Y+12),(X+sg*61,Y-7)],'b6f17d',4)
            for k in range(4):s.path([(X-38+19*k,Y+4-3*k),(X-30+19*k,Y-23)],'a1e075',2)
    def bag(x,y,f,branch):
        if branch:shoot(x,y-37)
        s.bar(x,y-256,329,460,'82e7ff',62,.14)
        s.path([(x-9,y),(x-149,y-80),(x-164,y-440),(x-132,y-480),(x+133,y-480),(x+164,y-440),(x+147,y-80),(x+9,y)],ICE,6,.86)
        s.bar(x,y-20,88,15,SUN,7)
        s.bar(x-142,y-307,12,245,ICE,6,.65)
        for j in range(51 if branch else 4):
            X=x-116+j*77%250;Y=y-420+(j*47+u*(12 if j%6==0 else 1))%316
            s.dot(X,Y,f*(6+j%8),CY,.82);s.dot(X-2,Y-3,f*3,W)
    if n in (1,8):
        im=photo('bag.jpg');s.pic(im,540,728,788+q*35)
        cite(s,'Ảnh thí nghiệm • USGS',1059)
        s.foot('Giọt nước trên thành túi' if n==1 else 'Hơi nước → nước lỏng')
    elif n==0:
        bag(540,997,E(q),True)
        s.foot('Cành vẫn nối với thân')
    elif n in (2,3):
        pair(s,'Túi trống','Túi có lá')
        for j in (0,1):bag(338+j*405,1050,q*.35 if n==2 else .35+.65*E(q),j)
        s.foot('Mô phỏng • cùng điều kiện ban đầu')
    elif n in (4,5,6,7):
        for i in range(7):
            for j in range(5):
                x=193+i*114+21*(j%2);y=514+112*j
                s.bar(x,y,108,106,'277864' if (i+j)%2 else '368268',38)
                s.oval(x+10,y,33,20,'49ad69',.55)
        opening=29+33*sin(u*1.5)+18*E(q)
        s.oval(540,739,214,273,'063139')
        for d in (-1,1):
            for j in range(24):
                a=-1.34+2.68*j/23;X=540+d*(37+(opening+60)*cos(a));Y=739+188*sin(a)
                s.dot(X,Y,67,'8add68')
            for j in range(9):
                a=-1.34+2.68*j/8;s.dot(540+d*(37+(opening+60)*cos(a)),739+188*sin(a),13,'277659')
        if n in (5,6,7):
            for j in range(10):
                f=(u*.31+.1*j)%1
                s.dot(540+(38+72*abs(f-.5))*sin(j*14),494+478*(f if n==5 else 1-f),13,SUN if n==5 else CY)
        s.foot(['Khí khổng • hình phóng đại','CO₂ đi vào lá','H₂O thoát ra dưới dạng hơi','Khuếch tán ra không khí'][n-4])
    else:
        s.bar(540,977,777,161,'774936',23)
        shoot(540,895)
        for j in range(-3,4):
            x=540+86*j;s.path([(540,893),(540+j*42,946),(x,1032)],'e3bc83',7)
        for j in range(28):
            f=(u*.21+j/28)%1
            s.dot(540+174*sin(j*3.3)*abs(f-.43),1036-569*f,8,CY,1 if f<.84 else .65)
        if n==10:
            s.bar(540,670,421,428,CY,47,.16)
            s.label('Ẩm hơn',795,520,38,CY)
            s.label('Ít gió',293,566,38,SUN)
        else:
            for j in range(8):s.dot(383+44*j,477-37*sin(j*.45)+8*sin(u+j),51,ICE,.75)
            s.flow(586,876,586,633,CY)
            pin(s,551,772,791,724,'Mạch gỗ')
        s.foot(['Rễ → mạch gỗ → lá','Không suy thẳng ra cả ngày','Một phần vòng tuần hoàn nước'][n-9])

DRAW={'leaf0':leaf, 'leaf1':leaf, 'leaf2':leaf, 'leaf3':leaf, 'leaf4':leaf, 'leaf5':leaf, 'leaf6':leaf, 'leaf7':leaf, 'leaf8':leaf, 'leaf9':leaf, 'leaf10':leaf, 'leaf11':leaf}
