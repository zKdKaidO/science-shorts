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

WOOD='d89d5b'
def wood(s,x,y,r,u,accent=False):
    s.ell(x,y+15,r*1.035,r*.87,'562e27')
    for i in range(17,0,-1):
        R=r*i/17
        s.ell(x+16*i/17,y,R,R*.84,mix('9c552e','f1c480',.24+.022*i+.19*(i%2)))
        s.ell(x+16*i/17,y,R*.968,R*.805,mix('a16033','f5cc8c',.34+.026*i))
    for a in (.25,2.31,-1.02):
        s.path([(x+r*p*cos(a+.02*sin(p*82)),y+r*.83*p*sin(a+.02*sin(p*82))) for p in np.linspace(.66,.99,10)],'743f28',4)
    if accent:
        arc(s,x+6,y,r*.43,r*.36,0,tau,MINT,10,.86,54)
        spot(s,x+6+cos(u)*r*.43,y+sin(u)*r*.36,MINT,10)
def house(s,u):
    s.bar(540,869,738,215,'754935',20)
    for i in range(28):
        s.ell(209+i*193%668,805+i*57%130,14+i%12,6,'ac704a')
    for i in (-1,1):
        s.bar(540+i*228,668,48,234,WOOD)
        s.path([(540+i*310,599),(540,455)],SUN,32)
    s.bar(540,772,782,30,SUN)
    for i in range(7):s.bar(510+i*10,860+5*cos(i),93-i*4,51,'262222',8,.99,i*.44)
    ring(s,540,867,86+7*sin(u*3),MINT,.9,4)
def portion(s,q):
    for i in range(100):
        x=540+42*(i%10-4.5);y=713+42*(i//10-4.5)
        bright=(i*37)%100<q
        if bright:ball(s,x,y,13,MINT)
        else:ring(s,x,y,11,GRAY,.39,2)
def tree(s,t):
    for i in range(5):
        x=540+129*cos(i*2.4);y=640+90*sin(i*2.4)
        s.path([(540,957),(541,823),(x,y)],WOOD,34 if i<2 else 15)
        s.ell(x,y,124,108,'207160')
        s.ell(x-16,y-29,98,79,'459956')
    for i in range(15):
        p=(t*.22+i/15)%1;X=216+(i*265)%647
        x=X+(540-X)*p
        y=481+457*p
        s.dot(x,y,9,MINT if i%6==0 else W)
    s.bar(540,961,590,10,WOOD)
def illustrate(s,k,j,t,q,u,D):
    if k==1:
        if j==0:house(s,u)
        elif j==1:
            portion(s,100-75*E(q*1.65));pill(s,540,990,'25 %',MINT,200)
        else:
            for i,x in enumerate((272,540,808)):
                if i==0:
                    s.bar(x,744,153,122,WOOD)
                    s.path([(x-99,693),(x,608),(x+99,693)],SUN,19)
                if i==1:
                    for z in range(6):
                        s.ell(x+13*sin(z+u*3),760-z*14,77-10*z,53+z*5,OR if z%2 else SUN)
                if i==2:wood(s,x,727,96,u)
                tip(s,x,912,('Nhà','Lửa','Gỗ')[i],MINT if int(3*q)==i else W)
    elif k==2:
        if j!=1:tree(s,u);tip(s,540,485,'CO₂',ICE,42)
        else:
            for i in range(49):
                x=540+(i%7-3)*81;y=705+(i//7-3)*63
                ball(s,x,y+6*sin(i+t),18,MINT if i==27 else GRAY)
            ring(s,783,704,36,MINT,.85,4)
            tip(s,540,989,'Carbon-14 màu xanh',MINT,32)
    elif k==3:
        if not j:
            photo(s,q,333,718,347,507)
            wood(s,734,707,175,u,True)
            tip(s,734,942,'Vòng gỗ',SUN,36)
        elif j==1:wood(s,531,727,308,u,True)
        else:
            for i,x in enumerate((369,708)):
                s.card(x,737,255,470)
                f=(1-.67*q) if i else 1
                s.bar(x,905-175*f,132,350*f,MINT if i else GRAY)
                tip(s,x,948,('Carbon bền','Carbon-14')[i],W,29)
    elif k==4:
        if j<3:
            frac=(100,100-50*E(1.75*q),50-25*E(1.75*q))[j]
            portion(s,frac)
            tip(s,540,986,['Ban đầu','Còn một nửa','Còn một phần tư'][j],MINT)
        else:
            for i,x in enumerate((288,540,792)):
                f=.5**i
                s.bar(x,927-191*f,151,382*f,MINT)
                tip(s,x,880-382*f,('100%','50%','25%')[i],W,41)
                tip(s,x,982,('0','5 730','11 460')[i],SUN)
    elif k==5:
        if j==0:house(s,t)
        elif j==1:wood(s,530,717,292,u,True)
        else:
            s.arrow(204,922,897,922,GRAY,4)
            s.arrow(204,922,204,489,GRAY,4)
            s.path([(219+i*6.45,860-3.05*i+70*sin(i*.12)) for i in range(101)],MINT,6)
            Y=715
            s.path([(204,Y),(885,Y)],SUN,3)
            for i in range(100):
                f=lambda z:860-3.05*z+70*sin(z*.12)-Y
                if f(i)*f(i+1)<0:
                    x=219+i*6.45;s.bar(x,819,19,205,SUN,7,.24+.13*sin(u*2));spot(s,x,Y,SUN,9)
            tip(s,617,982,'Năm lịch',ICE);tip(s,378,492,'Tuổi đo',ICE)
    elif not j:house(s,u)
    elif j==1:wood(s,531,731,312,u,True)
    else:
        s.arrow(170,747,910,747,GRAY)
        for i,x in enumerate((249,564,825)):
            if i==2 and j==2:continue
            s.bar(x,742,5,166,WOOD)
            spot(s,x,746,MINT if i!=2 else SUN)
            if i==0:wood(s,x,572,71,u)
            if i==1:
                for z in range(4):s.ell(x+7*cos(t*4),594-z*16,53-z*11,43,OR if z%2 else SUN)
            if i==2:tip(s,x,570,'?',SUN,74)
            tip(s,x,880,('Tạo vòng','Đốt gỗ','Xây nhà?')[i],ICE,33)
        if j==3:tip(s,540,973,'Mốc xây nhà chưa xác định',SUN,31,590)
