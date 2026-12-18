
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


@lru_cache(None)
def globe():
    y,x=np.mgrid[-1:1:600j,-1:1:600j]
    r=x*x+y*y; z=np.sqrt(np.maximum(0,1-r))
    a=y+.05*x*x
    shade=(.49+.51*np.clip(z-.4*x-.45*y,0,1)+.046*np.sin(37*a)+.035*np.sin(88*a)+.018*np.cos(167*a))[:,:,None]
    c=np.array([246,194,125])[None,None,:]-np.maximum(y[:,:,None],0)*[40,35,0]
    return bitmap(c*shade,np.clip((1-r)*230,0,1))
def planet(s,x,y,r,slope):
    for half in range(2):
        if half:s.pic(globe(),x,y,2*r)
        for a,b,c in [(2.13,10,'9f8c7a'),(1.98,14,'e0caac'),(1.79,12,'f7dfb0'),(1.68,6,'c7a589'),(1.52,9,'967a69')]:
            arc(s,x,y,r*a,r*a*slope,c,max(1.6,b*r/140*min(1,5*slope)),0 if half else pi,pi if half else tau,.98,42)
def sat(s,n,q):
    for j in range(88):
        s.dot(120+j*83%850,408+j*67%670,1+j%3,ICE,.5+.38*sin(j+s.u))
    if n in (0,1,10,11):
        high=n==0
        box=(0,25,600,267) if high else (0,331,600,579)
        w=822+q*26
        s.pic(photo('hst.jpg',box),540,744,w)
        if n>=10:
            for x,y,tx,label in [(56,416,270,'Tethys'),(126,437,486,'Dione')]:
                X=540+(x-300)*w/600;Y=744+(y-455)*w/600
                arc(s,X,Y,21,21,SUN,3)
                s.path([(X+7,Y-20),(tx,548)],SUN,3)
                s.label(label,tx,504,41,SUN)
        else:s.label('01.12.1994' if high else '22.05.1995',540,495,46,SUN)
        cite(s,'NASA / Hubble  •  WFPC2',985)
        s.foot(['Ánh sáng nhìn thấy','Ảnh qua kính lọc hẹp'][n] if n<2 else 'Tethys  ·  Dione' if n==10 else 'Ít ánh sáng lấn át hơn')
    elif n<4:
        v=.98-.36*E(q) if n==2 else .62-.61*E(q*1.28)
        s.halo(540,754,445,CY,.27)
        for j in range(4):s.oval(540,750-j*4,302,302*v,'298bc5' if j<3 else '7ee0f3')
        s.oval(540,738,242,242*v,'30749b')
        s.oval(540,738,201,201*v,'91ebfb')
        for i in range(10):
            t=tau*i/10+s.u*.44;s.dot(540+277*cos(t),738+277*v*sin(t),6,W)
        s.foot('Cùng đường kính • khác góc nhìn')
    elif n in (4,5,6):
        f=.34 if n!=5 else .37-.35*E(q)
        planet(s,540,730,160,f)
        if n==4:
            for j in range(19):
                a=j*.32+s.u*.27
                if sin(a)>0 or abs(cos(a))>.59:s.dot(540+330*cos(a),730+112*sin(a),3+j%5,W)
            s.foot('Chủ yếu là băng nước')
        elif n==5:s.foot('Mỏng so với bề rộng')
        else:s.foot('Trục quay giữ hướng gần cố định')
    elif n==7:
        s.halo(540,755,192,OR,.83);orb(s,540,755,55,SUN)
        arc(s,540,755,336,213,DIM,4)
        for j in range(4):
            a=j*pi*.5+.24;s.dot(540+336*cos(a),755+213*sin(a),9,W)
        a=.24+tau*q
        planet(s,540+336*cos(a),755+213*sin(a),47,.3)
        s.foot('Một vòng ≈ 29,4 năm Trái Đất')
    else:
        t=E(q);h=163*(1-2*t) if n==8 else 92*cos(t*3*pi)
        s.path([(146,748),(939,748)],ICE,3,.49)
        planet(s,721,748,102,.032)
        orb(s,235,748+h,49,'3c9df7')
        s.path([(277,748+h*.91),(712,748)],SUN,5)
        s.label('Trái Đất',236,748+h+91,33,CY)
        s.label('Sao Thổ',730,552,39,SUN)
        s.foot('Đường ngắm cắt mặt phẳng vành')
        cite(s,'Sơ đồ góc nhìn • không theo tỉ lệ',1210)

DRAW={'sat0':sat, 'sat1':sat, 'sat2':sat, 'sat3':sat, 'sat4':sat, 'sat5':sat, 'sat6':sat, 'sat7':sat, 'sat8':sat, 'sat9':sat, 'sat10':sat, 'sat11':sat}
