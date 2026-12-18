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

def scanner(s,u,sites=(),half=False):
    s.halo(540,732,376,SKY,.22)
    for i in range(36):
        a=tau*i/36
        if half and cos(a)<-.01:continue
        x=540+263*cos(a);y=732+263*sin(a)
        hit=i in sites
        s.bar(x,y,56,38,'384e71',6,1,a)
        s.bar(x,y,43,30,SUN if hit else SKY,5,1 if hit else .47,a)
        if hit:s.halo(x,y,45,SUN,.92)
def phantom(s,hot=False):
    s.ell(540,732,188,161,'365775')
    for side in (-1,1):
        s.ell(540+side*76,724,62,113,'142d4e')
    s.ell(540,816,31,47,'7e8f99')
    if hot:
        for ox,oy,m in [(0,70,54),(-75,-34,45),(74,5,28)]:
            s.halo(540+ox,732+oy,m*1.38,OR,.78)
            s.halo(540+ox,732+oy,m,SUN,.97)
def chord(s,a,x=540,y=732,c=MINT,w=3,alpha=.81):
    ca,sa=cos(a),sin(a)
    b=(x-540)*ca+(y-732)*sa
    r=sqrt(max(0,b*b+263**2-(x-540)**2-(y-732)**2))
    s.path([(x+ca*(v-b),y+sa*(v-b)) for v in (-r,r)],c,w,alpha)
def illuminate(s,q,event=0):
    scanner(s,q,(0,18))
    X=540-100*event
    chord(s,0,c=SUN,w=4)
    for x in (277,803):
        spot(s,X+(x-X)*min(q*1.56,1),732,SUN,9)
    spot(s,X,732,MINT,16)
def illustrate(s,k,j,t,q,u,D):
    if k==1:
        if j==3:scanner(s,u);phantom(s,True)
        else:
            illuminate(s,(u*.51)%1,E(q*2) if j==2 else 0)
            if j==1:tip(s,540,642,'?',SUN,73)
    elif k==2:
        if j==2:
            nucleus(s,415,750,141,6,5,u*.25)
            x=544+267*((t*.45)%1)
            ball(s,x,742,22,MINT)
            s.arrow(582,638,821,638,MINT,5)
            tip(s,741,847,'Positron',MINT,36)
        else:
            scanner(s,u);phantom(s)
            for z in range(1,int(86*E(q*1.5))+1 if j==1 else (87 if j==3 else 1)):
                r=sqrt(z/86)*.84;a=z*2.4
                x=540+170*r*cos(a);y=732+148*r*sin(a)
                if j==3:
                    x=540+76*((-1)**z)+44*r*cos(a);y=732+80*r*sin(a)
                s.dot(x,y,4+2*sin(z+t*3),MINT)
    elif k==3:
        if j==0:
            nucleus(s,301,722,99,6,5,u*.12)
            pts=[(363+38*a,728+24*sin(a*.82)-a*7) for a in range(10)]
            s.path(pts,MINT,4);spot(s,*pts[int(q*9)],MINT,13)
            tip(s,296,927,'Phát hạt',W);tip(s,745,927,'Hủy cặp',MINT)
            ball(s,731,677,19,SKY)
        elif j in (1,2):
            sep=187 if j==1 else 187-156*E(q*1.3)
            for side in (-1,1):
                X=540+sep*side;c=MINT if side<0 else SKY
                ball(s,X,735,44,c);tip(s,X,735,'+' if side<0 else '−',NAV,42)
                tip(s,540+side*182,896,'Positron' if side<0 else 'Electron',c,38)
            if j==2:s.halo(540,733,155,SUN,E(q*1.35))
        else:
            spot(s,540,731,SUN,17)
            for side in (-1,1):
                photon(s,540,731,540+side*317,731-side*114,SUN,u*3)
                tip(s,540+side*277,731-side*215,'511 keV',W,33)
    elif k==4:
        if j==2:
            for i,c in enumerate((MINT,SUN)):
                y=629+i*207
                tip(s,220,y-47,'A' if not i else 'B',c,45)
                s.bar(565,y,658,4,GRAY)
                x=525+i*24
                s.bar(543,y-40,118,159,SKY,5,.16)
                s.path([(v,y-125*exp(-((v-x)/24)**2)) for v in range(250,889,6)],c,6)
            s.arrow(230,920,880,920,GRAY,4)
            tip(s,540,972,'Thời gian',W)
        else:
            scanner(s,u,[0] if not j else [0,18],not j)
            if not j:
                for h in range(-3,4):
                    s.arrow(285,732+h*68,788,732,CY,4,.38+.22*cos(u*3+h))
            else:chord(s,0,c=SUN,w=6)
    elif k==5 or j==2:
        scanner(s,u,[0,18] if j<2 else [])
        if k==5 and j<=1:
            chord(s,0,c=MINT,w=4)
            s.bar(540-76*j,732,402 if j==0 else 89,48,MINT,20,.36)
            if j:tip(s,474,623,'Gần đầu dò đến sớm',MINT,28,339)
        else:
            phantom(s)
            N=int(E(min(1,q*1.8))*112) if j==2 else 112
            if k==6:N=int(120*E(q*1.8))
            for h in range(N):
                x,y=((-75,-34),(74,5),(0,70))[h%3]
                chord(s,h*1.219,540+x+18*sin(h*14),732+y+14*cos(3*h),MINT,2,.19)
            if j==3 or k==6 and q>.71:phantom(s,True)
    else:
        s.card(540,733,654,514)
        s.ell(540,735,248,220,'18314c')
        phantom(s,True)
        if j:ring(s,464,698,59+9*sin(3*t),ICE,.85,4)
