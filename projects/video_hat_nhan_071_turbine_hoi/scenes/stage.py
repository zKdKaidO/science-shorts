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

def pipe(s,pts,c,u,water=7):
    s.path(pts,'203954',24)
    s.path(pts,c,13,.65)
    lens=[0]
    for (x,y),(X,Y) in zip(pts,pts[1:]):lens.append(lens[-1]+abs(x-X)+abs(y-Y))
    for i in range(water):
        v=((i/water+.16*u)%1)*lens[-1]
        j=bisect_right(lens,v)-1;f=(v-lens[j])/(lens[j+1]-lens[j])
        x,y=pts[j];X,Y=pts[j+1]
        s.dot(x+(X-x)*f,y+(Y-y)*f,5,W)
def blade(s,x,y,r,u):
    s.halo(x,y,r*1.5,SKY,.3)
    ring(s,x,y,r*1.08,GRAY,1,11)
    for i in range(15):
        a=tau*i/15+2.4*u
        X=x+r*.62*cos(a);Y=y+r*.62*sin(a)
        s.bar(X,Y,r*.8,r*.17,mix('496077','e8ffff',.5+.44*cos(a)),4,1,a+.28)
    ball(s,x,y,r*.33,GRAY);s.dot(x,y,r*.105,NAV)
def plant(s,u,row,reveal=False,steam=False):
    s.bar(530,row,806,203,'172e46',31)
    s.flow(355,row,536,row,SKY,4,1.5)
    s.bar(720,row,198,19,GRAY)
    blade(s,595,row,72,u)
    s.bar(829,row,123,142,'49708b',18)
    for i in range(6):s.bar(793+i*14,row,5,109,GRAY)
    s.path([(851,row-47),(825,row+2),(855,row+2),(815,row+53)],SUN,10)
    if reveal:
        if row<700:
            for z in (0,1,2):s.ell(248+9*sin(u*4+z),row+19-z*19,56-z*14,54,RED if not z else OR if z==1 else SUN)
        else:e.draw_nucleus(s.im,'Au',246,row,63)
    else:
        s.bar(255,row,215,178,'385270',24)
        tip(s,255,row,'?',SUN,68)
    if steam:tip(s,433,row-51,'Hơi',SKY,31)
def loop(s,u,both=True,cold=False):
    s.bar(248,721,212,300,'415772',62)
    s.bar(248,721,169,255,'16394f',49)
    for l in range(5):s.bar(191+28*l,735,14,158,OR,5)
    s.bar(525,724,190,386,'396387',55)
    for l in range(5):s.ell(525+24*sin(l+u),684-l*23,30,19,ICE,.38)
    pipe(s,[(261,645),(490,645),(490,820),(261,820)],OR,u,8)
    tip(s,260,939,'Lò',W,33)
    tip(s,517,984,'Bộ tạo hơi',W,32)
    if both:
        pipe(s,[(566,628),(566,527),(782,527),(782,628)],SKY,u)
        pipe(s,[(782,706),(782,896),(567,896),(567,826)],SKY,u)
        blade(s,783,665,83,u)
        s.bar(785,838,156,84,'52889e',18)
        tip(s,789,973,'Bình ngưng',ICE,29)
        if cold:pipe(s,[(935,804),(726,804),(726,856),(935,856)],MINT,u)
def exchange(s,u,j):
    s.bar(541,742,650,491,'1e5576',46)
    s.bar(386,745,293,441,'844233',30)
    s.bar(552,742,24,486,GRAY,4)
    for i in range(26):
        p=i*.611+u*.19
        x=265+i*97%233
        if j!=1:ball(s,x,558+369*(p%1),9,OR)
        if j!=2:ring(s,595+i*91%229,930-371*(p%1),7+3*(i%4),SKY,.78)
    tip(s,377,476,'Nước nóng',OR,34)
    tip(s,718,476,'Nước và hơi',SKY,34)
    if j==3:
        for i in range(3):
            y=625+i*111
            s.arrow(439,y,664+32*sin(3*u),y,SUN,7)
        pill(s,550,1021,'Vách kim loại',ICE,306,62,29)
def illustrate(s,k,j,t,q,u,D):
    if k==1 or k==6 and j<3:
        plant(s,u,588,k==6,j!=0)
        plant(s,u,874,k==6 and j>=1,j!=0)
        if k==1 and j==2:s.arrow(798,733,267,733,SUN,6)
        if k==6:tip(s,242,728,'Than',OR,32);tip(s,242,1020,'Phân hạch',CY,29)
    elif k==2:
        if not j:loop(s,u)
        else:exchange(s,u,j)
    elif k==3:
        if not j:loop(s,u,False)
        elif j==1:
            nucleus(s,588,731,179,22,32,u*.11)
            ball(s,150+321*E(q*1.22),726,22,GRAY)
            tip(s,264,617,'Neutron',GRAY,34)
        else:
            f=E(q*1.6) if j==2 else .93+.06*sin(4*t)
            for h in (-1,1):
                nucleus(s,541+h*(112+121*f),731+74*h*f,99,9,16,.7*u+h)
                for z in (-1,1):ball(s,539+z*f*110,735+h*242*f,13,GRAY)
                if j>2:s.arrow(540+71*h,721+153*h,540+233*h,721+193*h,SUN,6)
    elif k==4:
        if j<2:
            for i in range(54):
                x=540+77*(i%9-4);y=736+76*(i//9-2.5)
                scale=5+15*(q if j==0 else 1)
                ball(s,x+scale*cos(i+8*u),y+scale*sin(u*9+3*i),23,mix(GRAY,OR,q if not j else 1))
            if j==0:
                for h in (-1,1):nucleus(s,540+h*(48+203*(1-(1-q)**3)),720,53,4,5,t)
        else:loop(s,u,False)
    elif k==5:
        if j==0:
            photo(s,q,322,723,337,462)
            blade(s,742,727,158,u)
        elif j==1:
            s.bar(531,733,427,41,GRAY)
            blade(s,342,734,172,u)
            s.bar(736,728,307,318,'304c68',35)
            s.path([(610+l*4,730+81*sin(.12*l-4*t)) for l in range(64)],SUN,6)
            tip(s,338,984,'Trục quay',W);tip(s,736,984,'Máy phát',W)
        else:loop(s,u,True,j==3)
    else:
        for i,(name,c) in enumerate([('Nhiệt từ phân hạch',OR),('Hơi nước sinh công',SKY),('Máy phát tạo điện',SUN)]):
            y=527+i*207;s.card(540,y,616,126);tip(s,540,y,name,c,46,595)
            if i<2:s.arrow(540,y+75,540,y+133,ICE,5)
            s.dot(262,y,8+2*sin(3*u+i),c)
