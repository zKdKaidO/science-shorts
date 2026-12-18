"""Sơ đồ hạt nhân theo giây đã căn giọng."""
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
SPECIAL='αβγν₀₁₂₃₄₅₆₇₈₉⁴⁶¹²³⁰→÷−×Δερ→⁺⁻≈√½·≠≤≥'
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
def arc(s,x,y,rx,ry,lo,hi,c=ICE,w=4,a=1,n=32):
    pts=[(x+rx*cos(t),y+ry*sin(t)) for t in np.linspace(lo,hi,n+1)]
    s.path(pts,c,w,a)



from core import the_chu
from core.visual import vector_layer
from bisect import bisect_right
import json
from PIL import ImageOps, ImageDraw
STYLE=json.loads((HERE/'style.json').read_text(encoding='utf-8'))
ACC=STYLE['accent']
GRAY='afc2d5'
def ball(s,x,y,r,c=RED,a=1):
    e.sphere(s.im,*s.pt(x,y),r*s.z,col(c),s.a*a)
def vec(s,pts,c=ICE,w=4,a=1):
    s.path(pts,c,w,a)
def tip(s,x,y,txt,c=ICE,n=32,m=385):
    s.label(txt,x,y,n,c,m)
def pill(s,x,y,txt,c=MINT,w=290,h=66,n=34):
    s.bar(x,y,w,h,mix(NAV,c,.15),h*.45,.97)
    s.label(txt,x,y,n,c,w-20)
def ring(s,x,y,r,c=CY,a=1,w=3):s.dot(x,y,r,c,a,w)
def nucleus(s,x,y,r,protons=2,neutrons=2,phase=0):
    pos=[]
    count=protons+neutrons
    for i in range(count):
        a=i*2.39996+phase
        rho=sqrt((i+.65)/count)
        pos.append((sin(a)*rho,cos(a)*rho,cos(a+phase)*.3+rho,'p' if i*protons//count!=(i+1)*protons//count else 'n'))
    for dx,dy,_,part in sorted(pos,key=lambda p:-p[2]):
        ball(s,x+dx*r*.78,y+dy*r*.78,r*min(.51,1.22/sqrt(count)),RED if part=='p' else GRAY)
def atom(s,x,y,r,protons=6,neutrons=6,el=6,phase=0):
    s.halo(x,y,r*1.5,CY,.19)
    for j in range(1+(el>2)):
        rad=r*(.60 if j==0 else 1)
        ring(s,x,y,rad,SKY,.41,3)
        for l in range(2 if not j else 4):
            if (0 if not j else 2)+l<el:
                a=phase*(1.5 if not j else 1)+l*pi/(1+j)
                px=x+rad*cos(a);py=y+rad*sin(a)
                ball(s,px,py,r*.071,CY);s.halo(px,py,r*.15,CY,.7)
    nucleus(s,x,y,r*.405,protons,neutrons,phase*.12)
def photon(s,x,y,X,Y,c=SUN,phase=0):
    pts=[]
    th=atan2(Y-y,X-x)
    for j in range(38):
        t=j/37;d=11*sin(8*pi*t+phase)*sin(pi*t)
        pts.append((x+(X-x)*t-d*sin(th),y+(Y-y)*t+d*cos(th)))
    s.path(pts,c,4)
    s.arrow(*pts[-2],X,Y,c,5,head=16)
def spot(s,x,y,c=SUN,r=15,a=1):
    s.halo(x,y,r*3,c,a*.8);s.dot(x,y,r,c,a);s.dot(x-r*.18,y-r*.22,r*.48,W,a*.92)
def source_image():
    details=STYLE['photo']
    picture=ImageOps.exif_transpose(Image.open(HERE/'assets'/details['file'])).convert('RGBA')
    picture.thumbnail((1700,1600),Image.Resampling.LANCZOS)
    mask=Image.new('L',picture.size)
    ImageDraw.Draw(mask).rounded_rectangle((0,0,picture.width-1,picture.height-1),radius=40,fill=255)
    picture.putalpha(mask)
    return picture
source_image=lru_cache(None)(source_image)
def photo(s,q,x=540,y=710,w=780,h=500):
    im=source_image()
    ratio=im.height/im.width
    width=min(w,h/ratio)*(.94+.06*E(q))
    s.bar(x,y,width+7,width*ratio+7,GRAY,18,.67)
    s.pic(im,x,y,width)
    mark=the_chu.ghi_nguon('Ảnh minh họa • '+STYLE['photo']['by'],size=26)
    e.blit(s.im,mark,*s.pt(x,y+h/2+32),a=s.a)
def animate(img,u,D,k,beats):
    j=max(0,bisect_right([v[0] for v in beats],u)-1)
    start,head,sub,tex=beats[j]
    end=beats[j+1][0] if j+1<len(beats) else D
    q=ramp((u-start)/max(.03,end-start));t=u-start
    s=Stage(img,u)
    s.pic(back(STYLE['bg']),540,960,1084)
    for z in range(35):
        x=(z*319+u*(z%5+3)+15*cos(z+u*.17))%1150-35
        y=(z*357-6*u+16*sin(z+u*.44))%1960-20
        s.dot(x,y,1+z%3,ICE,.06+.045*sin(.72*u+z))
    s.bar(540,261,582,52,NAV,26,.74)
    s.label(STYLE['tag'],540,261,30,ACC,560)
    s.label(head,540,359-9*E(t/.36),64,W,851)
    s.bar(540,419,115+62*E(t/.5),4,ACC,2,.82)
    # Each transition changes the diagram at the matching spoken clause.
    w=Stage(img,u,zoom=.986+.014*E(t/.32))
    illustrate(w,k,j,t,q,u,D)
    if tex:
        if sub:s.label(sub,540,1068,34,ICE,816)
        s.math(tex,64,1167)
    elif sub:
        s.label(sub,540,1138,48,ACC,815)
    for z in range(6):
        x=221+z*112
        s.bar(x,1482,97,5,GRAY,2,.22)
        v=1 if z<k-1 else u/D if z==k-1 else 0
        s.bar(x-48.5+48.5*v,1482,v*97,5,ACC,2)
    return 0.

# Hình riêng

def four(s,x,y,r,spacing,u):
    for i in range(4):
        a=u*.19+i*pi*.5+.55
        ball(s,x+cos(a)*spacing,y+sin(a)*spacing,r,RED if i%2 else GRAY)
def scales(s,j,u,show=True):
    for i,x in enumerate((334,746)):
        s.halo(x,730,255,SKY,.17)
        s.bar(x,863,358,124,'35566e',23)
        s.bar(x,856,324,86,'061923',13)
        s.bar(x,789,193,37,GRAY,8)
        s.bar(x,763,336,23,ICE,9)
        if i and j==0:tip(s,x,628,'?',SKY,98)
        else:
            four(s,x,623,43,60 if i else 105,u)
            s.label(('4,031883 u','4,001506 u')[i] if show else ('Nặng hơn','Nhẹ hơn')[i],x,858,47,MINT,312)
        tip(s,x,995,('Hạt rời','Hạt nhân')[i],W,37)
    if j>=2:tip(s,540,743,'>',SUN,55,71)
def levels(s,f,u):
    for y,c,msg in [(542,SKY,'Hạt rời'),(931,SUN,'Liên kết')]:
        s.bar(576,y,643,6,c);tip(s,804,y-42,msg,c,32,222)
    s.arrow(228,959,228,477,GRAY,6)
    four(s,510,832-168*f,31,43+75*f,u)
    s.arrow(716,898,716,588,MINT,5)
    tip(s,804,742,'Cấp vào',MINT,28,156)
def bowl(s):
    pts=[(159+i*9,571+323*(.5-.5*cos(i*tau/84))) for i in range(85)]
    s.path([(x,y+18) for x,y in pts],'22466c',26)
    s.path(pts,SKY,6)
def illustrate(s,k,j,t,q,u,D):
    if k==1:
        scales(s,j,u)
    elif k==2:
        if not j:
            e.draw_nucleus(s.im,'He',540,718,170)
            ring(s,540,718,235,ACC,.63,4)
        else:levels(s,E(q*1.55) if j==1 else 1-E(q*2),u)
    elif k==3:
        bowl(s)
        f=[.5,.5+.5*E(q),.5+.5*cos(q*pi*3.75)*exp(-3.5*q),.5][j]
        x=159+756*f;y=535+323*(.5-.5*cos(tau*f))
        ball(s,x,y,37,SUN)
        if j==1:s.arrow(366,829,366,535,MINT,7)
        if j==2:
            for z in range(5):
                r=50+140*((t*.5+z*.2)%1)
                arc(s,x,y,r,r*.84,pi*1.16,pi*1.84,OR,3,1-r/200,25)
        tip(s,530,999,'Chuyển động minh họa',ICE,33,590)
    elif k==4:
        ring(s,540,735,169 if j<2 else 278,MINT,.6,4)
        four(s,540,735,54,64+(1-E(q*2))*124 if j==0 else 64,u)
        if j!=1:
            photon(s,654,688,811,571,SUN,u*4)
            photon(s,421,766,278,907,SUN,u*4)
        else:tip(s,540,980,'Hệ được cân',ACC,35)
    elif k==5:
        if j<3:scales(s,2,u)
        else:
            s.halo(540,688,248,SUN,.28)
            e.draw_nucleus(s.im,'He',540,682,152)
            for z in range(10):
                a=z*tau/10+u*.25
                r=184+26*sin(3*u)
                s.path([(540+r*cos(a),682+r*sin(a)),(540+(r+42)*cos(a),682+(r+42)*sin(a))],SUN,5)
            pill(s,540,968,'0,030377 u' if j==3 else '28,3 MeV',ACC,400,76,46)
    elif j<3:
        f=1-E(q*2) if j==2 else 1
        ring(s,540,730,224,SKY,.68*f,4)
        four(s,540,730,53,76,u)
        for a in (u,u+pi):ball(s,540+224*cos(a),730+224*sin(a),23,CY,f)
        tip(s,540,1009,'2 electron' if j<2 else 'Chỉ phần nhân',MINT,34)
    else:levels(s,E(q*1.6),u)
