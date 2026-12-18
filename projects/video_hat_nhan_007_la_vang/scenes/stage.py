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

def field(s,u,reverse=False,mask=False):
    for a in (0,1):
        e.foil(s.im,*s.pt(533+a*7,720),10,230,col(SUN if a else OR),1,sheen=.5+.4*sin(u))
    for i in range(37):
        y=508+11.5*i
        a=(i*.619+u*.4)%1;X=150+761*a
        yy=y+(.0 if X<540 else (X-540)*.043*sin(i*26))
        s.path([(150,y),(540,y),(910,y+16*sin(i*26))],MINT,1.7,.11)
        s.dot(X,yy,4,MINT)
    for i in range(29):
        s.dot(920,507+15*i,5,SUN,.6+.38*sin(u*4+i))
    if reverse:
        pts=[(158,717),(439,717),(503,707),(522,680),(511,645),(150,488)]
        s.path(pts,RED,6)
        s.arrow(262,537,150,488,RED,6)
        spot(s,150,488,SUN,14+6*sin(u*6))
    if mask:s.bar(314,703,430,530,'080f1e',28,.8)
    pill(s,540,997,'Lá vàng',SUN,215)
def target(s,x,y,r,u):
    s.halo(x,y,r*2.6,OR,.6)
    e.draw_nucleus(s.im,'Au',*s.pt(x,y),r*s.z,1)
    s.label('+',x,y,max(22,round(r*.69)),W,96)
def illustrate(s,k,j,t,q,u,D):
    if k==1:
        s.bar(537,720,779,488,'142137',43,.77)
        for l in range(15):
            s.bar(508+(l%3)*6,506+l*30,60,35,mix('621c35','f75362',.52+.46*cos(l*2)),9)
        for i in range(18):
            y=503+(i*139)%420
            x=163+734*((u*.32+i*.531)%1)
            s.path([(x-38,y),(x,y)],SKY,5,.35)
            ball(s,x,y,11,SKY)
        if j:
            p=E(q) if j==1 else (t*.32)%1
            x=177+317*(1-abs(2*p-1));y=692-138*max(0,2*p-1)
            s.path([(177,692),(494,692),(177,554)],SUN,5,.75)
            ball(s,x,y,23,SUN)
            if p>.54:s.arrow(282,600,177,554,SUN,5)
        tip(s,509,1007,'Tấm rèm nhìn từ trên xuống',ICE,33,650)
    elif k==2:
        x,y=540,741
        ring(s,x,y,264,SKY,.45,3)
        e.foil(s.im,*s.pt(x,y),13,141,col(SUN),1,sheen=sin(t))
        s.bar(233,y,136,98,GRAY,13);s.bar(251,y,100,48,NAV,10)
        for h in (-1,1):s.bar(356,y+h*56,25,80,GRAY,2)
        ang=0 if j<3 else -2.6*E(q)
        X=x+264*cos(ang);Y=y+264*sin(ang)
        arc(s,x,y,264,264,ang-.22,ang+.22,MINT,20,1,16)
        if j:
            for l in range(6):
                a=(u*.74+l/6)%1
                if a<.5:s.dot(291+(x-291)*a*2,y,7,SUN)
                else:s.dot(x+(X-x)*(2*a-1),y+(Y-y)*(2*a-1),7,SUN)
        if j>=2:spot(s,X,Y,MINT,11+6*cos(t*12))
        tip(s,249,860,'Nguồn',ICE,31)
        tip(s,642,911,'Lá vàng',SUN)
        if j==2:tip(s,823,632,'Màn',MINT)
    elif k==3:
        if j==0:
            for x in (288,540,792):
                s.halo(x,719,185,OR,.62);ring(s,x,719,122,OR,.53)
                for l in range(13):tip(s,x+90*cos(l*2.4)*sqrt(l/13),719+90*sin(l*2.4)*sqrt(l/13),'+',SUN,30)
            s.arrow(135,664,927,631,MINT)
            spot(s,145+777*((t*.31)%1),664-33*((t*.31)%1),MINT)
        else:
            field(s,u,j>=3)
            if j>=2:s.arrow(548,562,851,460,SUN,5)
    elif k in (4,5):
        if k==4:
            target(s,729,737,115,u)
            ring(s,729,737,189,OR,.36)
            s.path([(146,737),(526,737)],SUN,3,.5)
            p=(u/D)*1.04
            x=150+385*(1-(1-min(1,p/.75))**2) if j<3 else 535-371*q*q
            if j<3:x=150+382*(1-(1-min(1,u/(D*.61)))**2)
            if j>=1:s.arrow(x,653,x-40-115*ramp((x-180)/350),653,RED,7)
            e.draw_nucleus(s.im,'He',*s.pt(x,737),39,1)
            tip(s,x,849,'Alpha',MINT)
            tip(s,729,967,'Hạt nhân vàng',SUN,35,364)
            if j>=3:s.arrow(520,517,296,517,MINT,6)
        elif j<2:
            target(s,563,753,61,u)
            # Repulsive Coulomb orbits, integrated with a fixed energy.
            for ix,(pts,c) in enumerate(zip(orbits(),(SUN,CY,MINT))):
                if j==0 and ix==2:continue
                cut=min(len(pts)-1,int(len(pts)*((t*.23+ix*.13)%1)))
                s.path(pts,c,4,.72);spot(s,*pts[cut],c,10)
        else:
            for a in range(4):
                for b in range(3):
                    x=278+176*a;y=562+166*b
                    ring(s,x,y,79,SKY,.54)
                    ball(s,x,y,12,OR)
            for i in range(20):
                X=139+797*((u*.22+i*.152)%1);y=476+25*i
                s.dot(X,y,5,MINT);s.path([(X-52,y),(X,y)],MINT,3,.46)
            if j==3:
                s.path([(138,717),(753,717),(775,728),(778,743)],SUN,4)
                s.arrow(778,743,219,954,SUN)
    elif j<2:
        x=540;y=734
        ring(s,x,y,258,SKY,.32)
        for l in range(3):
            a=l*pi/3
            z=np.linspace(0,tau,62)
            s.path([(x+322*cos(b)*cos(a)-107*sin(b)*sin(a),y+322*cos(b)*sin(a)+107*sin(b)*cos(a)) for b in z],SKY,3,.53)
            b=u*(.7+l*.14)+l
            spot(s,x+322*cos(b)*cos(a)-107*sin(b)*sin(a),y+322*cos(b)*sin(a)+107*sin(b)*cos(a),CY,11)
        target(s,x,y,39+51*(j==1)*E(q*2),u)
    else:field(s,u,j==3,j==2)
@lru_cache(None)
def orbits():
    paths=[]
    for b in (25,107,213):
        x,y=-411.,-float(b);vx,vy=1.,0.;p=[]
        for i in range(1400):
            if i%8==0:p.append((563+x,753+y))
            rc=49/(x*x+y*y)**1.5;vx+=rc*x;vy+=rc*y;x+=vx;y+=vy
            if y< -298 or x>376 or x< -417:break
        paths.append(p)
    return paths
