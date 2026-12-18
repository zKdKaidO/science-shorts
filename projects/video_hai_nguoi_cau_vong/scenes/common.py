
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


from math import asin
def ray(s,m=1,q=1,c=SUN,eta=1.331,idx=0):
    # Snell với giọt hình tròn, trục y hướng xuống.
    a=(59.4 if m==1 else -71.8)*pi/180
    b=asin(sin(a)/eta)
    origin=np.array([572.,724.])
    p=np.array([-cos(a),-sin(a)])
    d=np.array([cos(a-b),sin(a-b)])
    pts=[np.array([-1.93,p[1]]),p]
    for j in range(m+1):
        p=p-2*(p@d)*d
        pts.append(p)
        if j<m:d=d-2*(p@d)*p
    r=np.array([[cos(a-b),-sin(a-b)],[sin(a-b),cos(a-b)]])
    vec=r@d
    pts.append(p+vec*(.83 if m==1 else .84))
    ps=[origin+191*v for v in pts]
    for j,(A,B) in enumerate(zip(ps,ps[1:])):
        v=ramp((q*1.65)*(len(ps)-1)-j)
        if not v:continue
        z=A+v*(B-A)
        s.path([A,z],c,5 if idx==0 else 3)
        if idx==0:
            s.dot(*A,8,W)
            if v>.35:
                p=A+(z-A)*((s.u*.86)%1);s.dot(*p,8,SUN)
            if j==1:
                # Tia truyền qua mặt giọt.
                first=np.array([cos(a-b),sin(a-b)])
                s.path([B,B+(r@first)*135],ICE,3,.58*v)
    if idx==0:s.dot(*ps[-1],9,c,ramp(3*q-2))
def rainbow(s,x,y,r,t=1,secondary=False):
    cols=['ff544d','ff974c','fee469','58e491','5db9ff','8087ff','be87ef']
    for j,c in enumerate(cols[::-1] if secondary else cols):
        R=r-10*j;arc(s,x,y,R,R,c,11,pi,pi+pi*max(.001,t),.69 if secondary else .97,64)
def rain(s,n,q):
    u=s.u
    if n in (0,11):
        s.pic(photo('belfort.jpg'),540,751,466+q*27)
        s.foot('Hai cung trên bầu trời Belfort' if n==0 else 'Góc nhìn từ ống kính')
        cite(s,'Ảnh minh họa • ALLIOT Brigitte / CC0',1215)
    elif n in (2,3,4,10):
        s.halo(572,724,397,CY,.32)
        s.dot(572,724,191,CY,.21);arc(s,572,724,191,191,'97e4ff',6)
        arc(s,572,724,171,171,ICE,6,pi*1.47,pi*1.81,.46)
        if n==4:ray(s,1,q,'ba9aff',1.344,1)
        ray(s,2 if n==10 else 1,q,OR if n==4 else SUN)
        s.label('Ánh nắng',258,467 if n!=10 else 827,35,W)
        s.foot({2:'Đổi hướng khi đi vào nước',3:'Một phần ánh sáng thoát ra',4:'Mỗi màu lệch một góc khác nhau',10:'Hai lần phản xạ • đảo thứ tự màu'}[n])
    elif n==12:
        rainbow(s,540,946,292)
        rainbow(s,540,946,411,secondary=True)
        s.label('Cung phụ',540,458,40,W)
        s.label('Cung chính',540,865,41,W)
        s.foot('Hai dải màu đảo thứ tự')
    elif n==6:
        # Vòng tròn ở đáy nón được chiếu thành ellipse trong góc nhìn xiên.
        x,y=217,754
        X,Y=642,754
        s.oval(x,y,60,31,W);s.dot(x+27,y,28,CY);s.dot(x+33,y,16,NAV)
        s.path([(x+54,y),(933,y)],ICE,4,.75)
        for z in (-1,1):
            s.path([(x+46,y+z*36),(X,Y+z*310)],RED,4,.45)
        a=-pi*.5+q*tau*1.5
        P=(X+93*cos(a),Y+310*sin(a))
        arc(s,X,Y,93,310,RED,5,alpha=.42)
        arc(s,X,Y,93,310,RED,7,-pi*.5,min(a,1.5*pi))
        s.path([(x+51,y),P],SUN,7)
        s.dot(*P,14,SUN)
        s.label('Trục',854,806,34,DIM)
        s.foot('Cùng góc nhìn quanh một trục')
    elif n==5:
        x=225;y=922
        s.oval(x,y,66,34,W);s.dot(x+27,y,29,CY);s.dot(x+32,y,16,NAV)
        s.path([(x+47,y),(917,y)],ICE,4,.75)
        for j in range(7):
            X=535+j*36;Y=y-(X-x)*.9004;s.dot(X,Y,10,CY,.81)
        s.path([(x+44,y-39),(753,y-475)],RED,6)
        arc(s,x,y,220,220,SUN,6,-.733,0)
        s.label('42°',531,818,50,SUN)
        s.label('Trục đối Mặt Trời',680,980,39,W)
        s.foot('Góc nhìn tới giọt gửi ánh đỏ')
    else:
        s.halo(534,698,496,CY,.41)
        for i in range(100):
            x=141+i*643%790;y=458+((i*.1753+u*.14)%1)*425
            s.path([(x,y),(x-3,y+12)],ICE,3,.24)
        rainbow(s,540,887,357,E(q*2) if n==1 else 1)
        if n==7:s.foot('Đỏ ở ngoài • tím ở trong')
        else:
            for j in range(2):
                x=396+j*(217+(115*q if n>=8 else 44));c=[MINT,SUN][j]
                s.dot(x,923,33,c);s.bar(x,994,92,81,c,30)
                X=397+j*205+(q*93*j if n>=8 else 0)
                Y=887-sqrt(max(0,357**2-(X-540)**2))
                s.path([(x,911),(X,Y)],c,4,.83)
                s.dot(X,Y,13,c)
                arc(s,X,Y,22,22,W,3)
            s.foot('Mỗi vị trí nhận một chùm tia' if n<9 else 'Nhóm giọt có thể khác nhau')

DRAW={'rain0':rain, 'rain1':rain, 'rain2':rain, 'rain3':rain, 'rain4':rain, 'rain5':rain, 'rain6':rain, 'rain7':rain, 'rain8':rain, 'rain9':rain, 'rain10':rain, 'rain11':rain, 'rain12':rain}
