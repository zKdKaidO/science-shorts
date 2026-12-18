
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
        for t in [th+.44,th-.44]:self.path([(X,Y),(X-24*cos(t),Y-24*sin(t))],c,w,a)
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


@lru_cache(1)
def earth():
    z=photo('earth.jpg',(116,113,908,908)).copy()
    m=Image.new('L',z.size);ImageDraw.Draw(m).ellipse((2,2,z.width-2,z.height-2),255);z.putalpha(m);return z
def tide(s,n,q):
    u=s.u
    if n in (10,11):
        s.label('Mô hình minh họa',540,483,34,DIM)
        for j,x in enumerate([188,780,834,895]):
            s.bar(x,797,46,359,'796450',6)
            for i in range(7):s.bar(x,668+i*42,48,5,W,2)
        y=815+66*sin(q*tau-.9)+34*cos(q*2*tau)
        for j in range(5):
            wave(s,125,y+9*j,823,CY,9)
        s.bar(535,(y+1060)/2,808,1060-y,CY,2,.25)
        s.oval(482,y,205,43,'f86340')
        s.bar(480,y-23,364,38,ICE)
        s.bar(489,y-88,165,109,SUN,11)
        s.bar(478,y-165,11,93,ICE)
        for j in range(3):s.bar(443+j*46,y-101,34,33,NAV)
        s.foot('Độ sâu và bờ vịnh cũng quan trọng' if n==10 else 'Xem giờ nước lớn tại địa phương')
        return
    if n==7:
        for j in range(2):
            y=609+j*276
            s.bar(536,y,812,152,INK,23)
            for k in range(10):s.bar(150+(k*83-u*90)%802,y,39,4,DIM)
            x=579 if not j else 578-242*q*q
            s.bar(x,y,245,106,CY if not j else OR,43)
            s.bar(x,y,132,92,'286077',34)
            s.bar(x+18,y,54,96,ICE,12)
            s.arrow(x+135,y,x+218,y,W,7)
        s.label('Máy quay đi cùng xe xanh',540,454,39,CY)
        s.foot('Cả hai vẫn chạy về phía trước')
        return
    x,y=468,741
    s.halo(x,y,356,CY,.34)
    if n==0:
        s.pic(earth(),x,y,443);cite(s,'Ảnh Trái Đất • NASA / Apollo 17',1026)
    else:
        stretch=(.05+.25*E(q)) if n in (1,8,9) else 0
        s.oval(x,y,213*(1+stretch),213/(1+stretch),CY,.69)
        orb(s,x,y,161,'236b98')
        arc(s,x,y,211,211,ICE,3,alpha=.52)
    orb(s,886,741,52,'bbc1ce')
    for j in range(9):s.dot(886+28*cos(j*2),741+34*sin(j*2),7+j%5,INK,.28)
    s.label('Mặt Trăng',846,617,34,ICE,212)
    if n in (0,1,2):
        if n==0:s.arrow(652,y,780,y,SUN,7)
        if n==1:s.label('?',183,y,74,SUN)
        s.foot(['Lực hút về phía Mặt Trăng','Vì sao phía xa cũng có triều cao?','Một lớp nước đều bao quanh'][n])
    elif n in (3,4,5,6):
        s.path([(154,y),(791,y)],ICE,3,.55)
        f=E((q-.25)*5.4) if n==6 else 0
        for j,(name,c,ln) in enumerate([('Xa',OR,90),('Tâm',W,120),('Gần',MINT,150)]):
            X=x-211+j*211;dx=(ln-120*f)*(E(q*2.6) if n==4 else 1)
            s.label(name,X,472,40,c)
            s.path([(X,513),(X,712)],c,2,.56)
            if n>=4 and abs(dx)>12:s.arrow(X,y,X+dx,y,c,8)
            if n==6 and q>.24:
                s.path([(X,830),(X+120,830)],W,5,.78)
                s.bar(X,988,181,117,NAV,17,.95)
                s.label(['3 − 4','4 − 4','5 − 4'][j],X,961,35,c,186,E((q-.25)*8))
                s.label(['= −1','= 0','= +1'][j],X,1012,39,c,178,E((q-.4)*8))
            s.dot(X,y,7 if n==6 and f>.5 else 14,c)
        s.foot(['Ba mốc trên cùng một đường','Gia tốc do Mặt Trăng','Độ dài minh họa • đã phóng đại','a tương đối = a tại điểm − a tại tâm'][n-3])
        if n==6: cite(s,'Ví dụ giả định • so độ dài mũi tên',1203)
    else:
        for d in (-1,1):
            s.arrow(x+183*d,y,x+320*d,y,SUN,7)
            s.arrow(x,y+254*d,x,y+181*d,W,7)
        s.foot('Gia tốc tương đối' if n==8 else 'Hai phía cùng dâng • mô hình lí tưởng')

DRAW={'tide0':tide, 'tide1':tide, 'tide2':tide, 'tide3':tide, 'tide4':tide, 'tide5':tide, 'tide6':tide, 'tide7':tide, 'tide8':tide, 'tide9':tide, 'tide10':tide, 'tide11':tide}
