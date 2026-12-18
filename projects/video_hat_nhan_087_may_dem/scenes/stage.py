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

def module(s,x,y,text):
    s.bar(x+52,y+15,124,143,'071724',20)
    s.bar(x+46,y,124,143,GRAY,20)
    s.bar(x+47,y,110,127,NAV,14)
    s.bar(x-10,y,16,92,CY,6)
    s.bar(x+50,y-17,90,54,'041420',7)
    s.label(text,x+50,y-17,37,MINT,88)
    for i in range(3):s.dot(x+24+25*i,y+39,6,CY if i==int(s.u*5)%3 else DIM)
def comparison(s,values):
    for i,(name,a,b,mark) in enumerate(values):
        y=510+i*175
        tip(s,310,y,name,ICE,35,360)
        tip(s,804,y,mark,SUN,42,232)
        s.bar(540,y+59,764,58,INK,15)
        s.bar(158+.91*a,y+59,1.82*a,58,CY,11)
        s.bar(158+1.82*a+.91*b,y+59,1.82*b,58,GRAY,6)
    s.dot(265,998,13,CY);tip(s,382,998,'Nguồn')
    s.dot(663,998,13,GRAY);tip(s,737,998,'Nền')
def sunburst(s,x,y,r,t):
    s.halo(x,y,r,CY,.15)
    ring(s,x,y,r,SKY,.88,5)
    arc(s,x,y,r*.32,r,0,tau,SKY,3,.55)
    arc(s,x,y,r,r*.32,0,tau,SKY,3,.55)
    for z in range(16):
        a=z*pi/8
        v=(s.u*.45+z*.367)%1
        R=v*r
        dx=cos(a);dy=sin(a)
        s.path([(x+dx*R*.69,y+dy*R*.69),(x+dx*R,y+dy*R)],OR,4,.65)
        spot(s,x+dx*R,y+dy*R,OR,6)
    spot(s,x,y,SUN,15)
    if t:
        s.bar(x+r-7,y,49,49,MINT,5)
        s.bar(x+r-7,y,36,36,INK,3)
        s.dot(x+r-7,y,10,MINT,.45+.36*sin(9*s.u))
def illustrate(s,k,j,t,q,u,D):
    near,far=('Gần',400,20,'420'),('Xa gấp đôi',100,20,'120')
    if k==1 or (k==2 and j<3):
        on=k==1
        X=465+(270*E(t/1.7) if j==2 else 270 if j>2 else 0) if on else 465
        y=732
        if on:
            for h in range(3):
                f=(u*.31+h/3)%1
                arc(s,195,y,535*f,535*f,-.39,.39,SUN,4,1-f)
            spot(s,195,y,OR,32)
            tip(s,195,581,'Nguồn',SUN)
            s.arrow(195,868,X,868,CY);s.bar(195,868,4,27,ICE)
            tip(s,(195+X)/2,920,'r' if j<2 else '2r',CY,47)
            s.path([(225,y),(X,y)],OR,4,.42)
            for h in range(4):spot(s,212+(X-212)*((u*.61+h*.25)%1),y,SUN,8)
        else:
            ring(s,195,y,43,DIM,.5)
            tip(s,215,581,'Không nguồn',DIM,34,262)
            for h in range(5):
                f=(u*.45+h/5)%1
                spot(s,240+(465-240)*f,732+(-1)**h*(115-h*22)*(1-f),GRAY,7)
            if j==2:
                pill(s,754,606,'Tự nhiên',GRAY,225)
                pill(s,754,870,'Hệ đo',GRAY,225)
        module(s,X,y,'420' if on and j==1 else '?' if on or not j else '20')
        tip(s,X+50,581 if on else 985,'Đầu dò' if not j else 'xung/phút',MINT,32,218)
        if on and j>=3:
            pill(s,350,517,'420 ÷ 2 = 210',RED if j==4 else ICE,340)
            pill(s,728,517,'420 ÷ 4 = 105',RED if j==4 else ICE,340)
    elif k==2:
        comparison(s,[('Máy ghi',400,20,'420'),('Riêng nền',0,20,'20'),('Riêng nguồn',400*E(t/.9),0,'400')])
    elif (k==3 and j<3):
        sunburst(s,504,738,65+169*(E(t/.75) if j==1 else 1) if j else 205,j==2)
        if j==2:
            tip(s,822,486,'Đầu dò',MINT,34,204)
            s.arrow(822,529,755,698,MINT,4)
    elif k==3 or (k==4 and j<3):
        for z,x in enumerate([285,710]):
            sunburst(s,x,722,(1+z)*99,True)
            tip(s,x,496,['r','2r'][z],ICE,44)
            if k==4:pill(s,x,989,[('S','4S'),('S','4S'),('100%','25%')][j][z],MINT,247)
    elif k==4:
        comparison(s,[('Nguồn gần',400,0,'400'),('Nguồn xa',100,0,'100'),('Nền',0,20,'20' if j==4 else '?')])
    elif k==5 and j==1:
        s.path([(143,927),(938,927)],DIM)
        for z,v in enumerate([113,125,119,109,134]):
            x=230+z*154
            h=v*2.62*E((t-z*.6)/.46)
            s.bar(x,927-h/2,85,h,CY)
            if h>10:tip(s,x,927-h-42,str(v),W,35)
            tip(s,x,983,'Phút '+str(z+1),DIM,28,146)
        for x in range(150,940,38):s.bar(x,613,18,3,SUN)
        tip(s,540,472,'Ví dụ mô phỏng',SUN)
    elif k==5 and j==2:
        s.bar(220,730,68,316,OR)
        module(s,756,730,'?')
        s.bar(564,499,432,40,GRAY)
        s.bar(561,797,59,279,SKY,11,.7)
        for y,Y in [(613,521),(701,722),(842,865)]:
            s.flow(248,y,529,Y,SUN,4)
            if Y==521:s.flow(529,521,733,702,SUN,4)
        tip(s,220,977,'Nguồn rộng',SUN,31,214)
        tip(s,560,977,'Hấp thụ',SKY)
        tip(s,775,569,'Tán xạ',ICE)
    elif k==6 and j<=1:
        for i,(title,c) in enumerate(zip(['Tăng khoảng cách','Giảm thời gian','Che chắn phù hợp'],[MINT,SKY,SUN])):
            y=538+190*i
            s.card(540,y,745,153)
            if i==0:
                end=295+79*E(t/1.7)
                spot(s,220,y,c);s.arrow(252,y,end,y,c)
            elif i==1:
                ring(s,291,y,54,c,1,5)
                a=min(pi,u*.54)-pi/2
                s.path([(291,y-37),(291,y),(291+33*cos(a),y+33*sin(a))],c,6)
            else:
                s.flow(207,y,308,y,c,2)
                s.bar(335,y,31,106,c)
            tip(s,656,y,title,c,36,437)
    else:
        comparison(s,[near,('Nguồn xa',100,0,'100'),far if k==5 or j==3 else ('Xa gấp đôi',100,20,'?')])
