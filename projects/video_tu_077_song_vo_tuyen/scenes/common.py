"""Hoạt hình thí nghiệm khí lí tưởng. Hình và số đo được tính từ thời gian cảnh."""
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
SPECIAL='Δε→⁺⁻≈√⟨⟩½·≠≤≥'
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
def particles(s,l,t,r,b,c,n=30,speed=1,size=9,seed=0,a=1):
    """Hạt bật qua lại giữa các thành, vị trí là hàm của thời gian."""
    u=s.u;w=r-l;h=b-t
    for j in range(n):
        k=j+seed*31+1
        X=l+size+(w-2*size)*tri(k*.713+u*(.31+(k%6)*.05)*speed)
        Y=t+size+(h-2*size)*tri(k*.347+u*(.53+(k%7)*.07)*speed)
        s.dot(X,Y,size,c,a);s.dot(X-size*.25,Y-size*.3,size*.33,W,.8*a)
def ground(img,u,bgk,k,n,tag):
    s=Stage(img,u)
    s.pic(back(bgk),540,960,1084)
    for i in range(24):
        x=(i*377+u*(5+i%8)+19*sin(i+u*.33))%1160-40
        y=(i*339-8*u+24*cos(i))%2020-50
        s.dot(x,y,1+i%3,ICE,.07+.06*sin(.72*u+i))
    s.bar(540,245,393,48,'0e2033',24,.8)
    s.label(tag,540,245,24,MINT,417)
    x0=540-(n-1)*30
    for j in range(n):
        s.bar(x0+j*60,1490,49,5,MINT if j<k-1 else DIM,2,1 if j<k-1 else .25)
    return s,x0
def play(img,u,D,bgk,k,shots,n=8,tag='VẬT LÍ 12     KHÍ LÍ TƯỞNG'):
    bg,x0=ground(img,u,bgk,k,n,tag)
    bg.bar(x0+(k-1)*60-24.5+max(.1,49*u/D)/2,1490,max(.1,49*u/D),5,SUN,2)
    for j,(at,kind,txt) in enumerate(shots):
        end=shots[j+1][0] if j+1<len(shots) else D
        if u<at-.19 or u>end+.19: continue
        q=ramp((u-at)/max(.01,end-at))
        a=(E((u-at+.19)/.38) if j else 1)*(1-E((u-end+.19)/.38) if j+1<len(shots) else 1)
        head=Stage(img,u,max(0,2*a-1))
        head.label(txt,540,340,61,W,844)
        scene=Stage(img,u,a,.955+.06*E(q) if (k+j)%2 else 1.012-.05*E(q),5*sin(u*.51),18*(1-a))
        scene.T=u-at;scene.L=end-at
        DRAW(scene,kind,q)
    return 0.

# ---------- dụng cụ dùng chung ----------
def piston(s,x,h,w,c,speed=1,lock=False,heat=False,y=969,top=452,n=32,cool=False):
    v=y-h;r=w/2
    s.halo(x,y-h/2,max(w,h)*.8,c,.2)
    s.bar(x,(y+top)/2,w,y-top+40,'6ca3ba',16,.17)
    s.bar(x,v+h/2,w-30,h,c,8,.14)
    particles(s,x-r+16,v+26,x+r-16,y-12,c,n,speed)
    for i in [-1,1]:
        s.bar(x+i*r,(y+top)/2,19,y-top+30,DIM,7)
        s.bar(x+i*r-4,(y+top)/2,6,y-top+20,W,3)
    s.bar(x,y+9,w+37,23,ICE,6)
    s.bar(x,(v+top)/2,32,max(1,v-top),DIM,4);s.bar(x-6,(v+top)/2,9,max(1,v-top),W)
    s.bar(x,top,w*.65,36,'ffb960')
    s.bar(x,v,w-14,47,ICE,8);s.bar(x,v-1,w-15,22,'547b92',6)
    if lock:
        for j in [-1,1]:
            s.bar(x+j*(r-8),v,67,24,RED,5);s.dot(x+j*r,v,7,NAV)
    if heat:
        s.halo(x,y+12,145,OR,.75);s.bar(x,y+39,w*.82,16,RED)
        for i in range(-2,3):s.arrow(x+i*w/7,y+58,x+i*w/7,y-7,OR,4)
    if cool:
        for i in [-1,1]:s.flow(x+i*(r+20),v+h/2,x+i*(r+150),v+h/2,CY,4)
def thermo(s,x,y,h,p,txt='',c=RED):
    p=ramp(p)
    s.bar(x,y-h/2,44,h,ICE,22);s.bar(x,y-h/2,22,h-24,'446488',11)
    s.dot(x,y,39,ICE);s.dot(x,y,31,c)
    s.bar(x,y-(h-26)*p/2,20,max(15,(h-26)*p),c,10)
    for i in range(11):
        s.bar(x+39,y-38-i*(h-61)/10,28 if i%5==0 else 14,3,ICE)
    if txt:s.label(txt,x,y-h-56,42,c,260)
def lcd(s,x,y,txt,w=320,c=MINT,cap=''):
    s.bar(x,y+7,w,98,'122332',23)
    s.bar(x,y,w,96,'8eafbe',23)
    s.bar(x,y,w-12,84,'071423',19)
    s.label(txt,x,y,46,c,w-34)
    if cap:s.label(cap,x,y-78,30,DIM,w+60)
def chart(s,series,xnames,ynames,xlab='',ylab='',dots=None,box=(232,942,625,421)):
    x,y,w,h=box
    s.bar(x+w/2-4,y-h/2-25,w+227,h+177,'071728',38,.65)
    for yy,v in ynames:
        Y=y-yy*h;s.path([(x,Y),(x+w,Y)],DIM,2,.32);s.label(v,x-62,Y,30,ICE,104)
    for xx,v in xnames:
        X=x+w*xx;s.path([(X,y),(X,y-h)],DIM,2,.23);s.label(v,X,y+41,30,ICE,129)
    s.arrow(x,y,x+w+37,y,ICE,4);s.arrow(x,y,x,y-h-23,ICE,4)
    if ylab:s.label(ylab,x+40,y-h-50,34,CY,300)
    if xlab:s.label(xlab,x+w-10,y+86,32,DIM,260)
    for points,c,p in series:
        for i,((a,b),(g,j)) in enumerate(zip(points,points[1:])):
            f=ramp(p*(len(points)-1)-i)
            if not f: break
            X=x+w*(a+(g-a)*f);Y=y-h*(b+(j-b)*f)
            s.path([(x+w*a,y-b*h),(X,Y)],c,8)
            if f<1 or i==len(points)-2:s.dot(X,Y,12,c)
    for d in dots or []:
        (a,b),c,al=d[0],d[1],(d[2] if len(d)>2 else 1)
        s.dot(x+w*a,y-h*b,17,c,al);s.dot(x+w*a,y-h*b,8,W,al)
    return lambda a,b:(x+w*a,y-h*b)
def bars(s,data,q,y0=754,label_w=363):
    n=len(data);h=min(204,562/n);f=.015+.985*E(q*1.9)
    for i,(t,v,c,r) in enumerate(data):
        y=y0+(i-(n-1)/2)*h
        s.label(t,329,y-51,40,ICE,label_w);s.label(v,768,y-51,44,c,339)
        s.bar(540,y+21,754,39,'294052',16)
        w=max(6,r*f*754);s.bar(163+w/2,y+21,w,39,c,min(w/2,16))
        s.dot(163+w,y+21,12,W,.79)
def table(s,head,rows,shown,y0=560,hl=None,widths=None):
    n=len(head);widths=widths or [760/n]*n;x0=540-sum(widths)/2
    s.card(540,y0+(len(rows)*92)/2+10,sum(widths)+60,len(rows)*92+130)
    xs=[];acc=x0
    for wd in widths:xs.append(acc+wd/2);acc+=wd
    for X,t in zip(xs,head):s.label(t,X,y0,36,CY,240)
    s.path([(x0,y0+40),(x0+sum(widths),y0+40)],DIM,3,.6)
    for i,row in enumerate(rows):
        f=ramp(shown-i)
        if f<=0:continue
        Y=y0+92*(i+1)
        if hl==i:s.bar(540,Y,sum(widths)+20,78,SUN,16,.14*f)
        for X,t in zip(xs,row):s.label(t,X,Y+12*(1-E(f)),46,SUN if (hl==i and t==row[-1]) else W,240,E(f))
def tag(s,x,y,txt,c=SUN,n=38,w=None,a=1):
    im_w=w or (len(txt)*n*.62+54)
    s.bar(x,y,im_w,n*1.7,'0a1828',n*.85,.86*a);s.bar(x,y,im_w-6,n*1.7-6,c,n*.8,.16*a)
    s.label(txt,x,y,n,c,im_w-30,a)


# ---------- dụng cụ chung cho chương Từ trường ----------
TAG_TU='VẬT LÍ 12     TỪ TRƯỜNG'
NRED='ff5a5f';SBLUE='4f8dff';CU='e08a4f'
def compass(s,x,y,r,ang,a=1,ring=True):
    """La bàn: ang tính bằng radian, 0 = đầu Bắc hướng lên màn hình."""
    if ring:
        s.dot(x,y,r+10,'0b1a2a',.9*a);s.dot(x,y,r+10,DIM,a,5)
        for j in range(12):
            t=j*tau/12;s.path([(x+r*.86*sin(t),y-r*.86*cos(t)),(x+r*.98*sin(t),y-r*.98*cos(t))],DIM,3,.6*a)
    dx,dy=sin(ang),-cos(ang)
    for f,w in [(0,r*.22),(.25,r*.17),(.5,r*.12),(.75,r*.07)]:
        s.path([(x+dx*r*.8*f,y+dy*r*.8*f),(x+dx*r*.8,y+dy*r*.8)],NRED,max(2,w),a)
        s.path([(x-dx*r*.8*f,y-dy*r*.8*f),(x-dx*r*.8,y-dy*r*.8)],W,max(2,w),a)
    s.dot(x,y,r*.1,ICE,a)
def magnet(s,x,y,L,H,vertical=False,north_first=True,a=1,lab=True):
    """Thanh nam châm thẳng; north_first: cực Bắc ở trái (hoặc ở trên)."""
    c1,c2=(NRED,SBLUE) if north_first else (SBLUE,NRED)
    t1,t2=('N','S') if north_first else ('S','N')
    if vertical:
        s.bar(x,y-L/4,H,L/2,c1,8,a);s.bar(x,y+L/4,H,L/2,c2,8,a)
        if lab:s.label(t1,x,y-L/4,min(46,H*.6),W,90,a);s.label(t2,x,y+L/4,min(46,H*.6),W,90,a)
    else:
        s.bar(x-L/4,y,L/2,H,c1,8,a);s.bar(x+L/4,y,L/2,H,c2,8,a)
        if lab:s.label(t1,x-L/4,y,min(46,H*.6),W,90,a);s.label(t2,x+L/4,y,min(46,H*.6),W,90,a)
def galv(s,x,y,val,r=120,cap='',a=1):
    """Điện kế số 0 ở giữa; val trong [-1, 1]."""
    s.bar(x,y-r*.35,r*2.3,r*1.5,'0b1a2a',26,.92*a);s.bar(x,y-r*.35,r*2.3,r*1.5,DIM,26,.18*a)
    for j in range(-5,6):
        t=j*.17;s.path([(x+r*.82*sin(t),y-r*.82*cos(t)),(x+r*.95*sin(t),y-r*.95*cos(t))],ICE,3 if j else 5,.8*a)
    s.label('0',x,y-r*1.12,26,ICE,60,a)
    t=max(-1,min(1,val))*.85
    s.path([(x,y),(x+r*.9*sin(t),y-r*.9*cos(t))],SUN,6,a);s.dot(x,y,10,SUN,a)
    if cap:s.label(cap,x,y+r*.55,30,DIM,r*2.4,a)
def ring_arrows(s,x,y,r,c,n=4,cw=True,a=1,phase=0,w=4):
    s.dot(x,y,r,c,.85*a,w)
    for j in range(n):
        t=j*tau/n+phase;px,py=x+r*cos(t),y+r*sin(t)
        d=1 if cw else -1
        tx,ty=-sin(t)*d,cos(t)*d
        hx,hy=px+tx*14,py+ty*14
        for sgn in [1,-1]:
            bx,by=hx-tx*18+sgn*ty*11*(-1),hy-ty*18+sgn*(-tx)*11*(-1)
            s.path([(hx,hy),(bx,by)],c,w+1,a)
def cur_sym(s,x,y,r,out=True,c=OR,a=1):
    """Dòng điện vuông góc mặt hình: chấm = đi ra, dấu nhân = đi vào."""
    s.dot(x,y,r,'0b1a2a',a);s.dot(x,y,r,c,a,5)
    if out:s.dot(x,y,r*.28,c,a)
    else:
        k=r*.5;s.path([(x-k,y-k),(x+k,y+k)],c,6,a);s.path([(x-k,y+k),(x+k,y-k)],c,6,a)
def coil_side(s,x,y,w,h,n,c=CU,a=1,glow=0):
    """Ống dây nhìn ngang, trục nằm ngang."""
    if glow:s.halo(x,y,max(w,h)*.7,c,.35*glow)
    s.bar(x,y,w,h,'0b1a2a',12,.35*a)
    for i in range(n):
        X=x-w/2+w*(i+.5)/n
        s.path([(X-w/n*.35,y-h/2),(X+w/n*.35,y+h/2)],c,max(2,min(7,w/n*.55)),a)
def wave(s,x0,x1,y,amp,k,ph,c,w=5,a=1,f=None,steps=90):
    pts=[]
    for i in range(steps+1):
        X=x0+(x1-x0)*i/steps
        pts.append((X,y-amp*(f(i/steps) if f else sin(k*(X-x0)+ph))))
    s.path(pts,c,w,a)
def dashed(s,x,y,X,Y,c=DIM,w=3,a=.7,n=14):
    for i in range(n):
        if i%2==0:
            f0,f1=i/n,(i+1)/n
            s.path([(x+(X-x)*f0,y+(Y-y)*f0),(x+(X-x)*f1,y+(Y-y)*f1)],c,w,a)
def wire_flow(s,pts,c=OR,on=1,speed=1,w=10,n=10):
    s.path(pts,c if on else '5a6b7a',w)
    if on<=0:return
    L=[0]
    for p,q in zip(pts,pts[1:]):L.append(L[-1]+sqrt((q[0]-p[0])**2+(q[1]-p[1])**2))
    for j in range(n):
        d=((s.u*speed*.25+j/n)%1)*L[-1]
        for i in range(len(pts)-1):
            if L[i]<=d<=L[i+1]:
                f=(d-L[i])/max(1e-6,L[i+1]-L[i]);p,q=pts[i],pts[i+1]
                s.dot(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f,7,W,on);break
def stopwatch(s,x,y,t,r=60,c=MINT,run=True):
    s.dot(x,y,r+8,'0b1a2a',.95);s.dot(x,y,r+8,c,1,5);s.bar(x,y-r-18,24,16,c,4)
    a=t*tau/4
    s.path([(x,y),(x+r*.8*sin(a),y-r*.8*cos(a))],SUN if run else c,5);s.dot(x,y,7,W)
    s.label(('%.1f s'%t).replace('.',','),x,y+r+38,30,c,200)
def bulb(s,x,y,on,r=50):
    if on>0:s.halo(x,y,r*3.2,SUN,.55*on)
    s.dot(x,y,r,mix('3a4656','ffe6a0',on));s.dot(x,y,r,ICE,.8,4)
    s.bar(x,y+r+16,r*.9,30,DIM,6)


# ---------- 077 • Sóng vô tuyến qua khoảng trống ----------
BG=3
EC='ff5a5f';BC='4f9dff'
def emwave(s,ph,x0=140,x1=940,y=760,A=150,k=.0157,n=26,curve=True,arrows=True,a=1,hl=None):
    s.arrow(x0-20,y,x1+60,y,W,4,.8)
    if curve:
        wave(s,x0,x1,y,A,k,-ph,EC,4,a*.7)
        pts=[(x0+(x1-x0)*i/90,y) for i in range(91)]
        s.path([(X+.55*A*sin(k*(X-x0)-ph)*.7,Y+.35*A*sin(k*(X-x0)-ph)*.7) for X,Y in pts],BC,4,a*.7)
    if arrows:
        for i in range(n):
            X=x0+(x1-x0)*i/(n-1);v=sin(k*(X-x0)-ph)
            s.path([(X,y),(X,y-A*v)],EC,4,a)
            s.path([(X,y),(X+.55*A*v*.7,y+.35*A*v*.7)],BC,4,a)
def DRAW(s,t,q):
    u=s.u;T=s.T
    if t=='space':
        for i in range(40):s.dot((i*263)%1080,420+(i*157)%700,2,W,.5)
        s.bar(220,560,120,60,'b9c4cf',10);s.bar(220,560,220,14,SKY,4)
        s.dot(860,980,110,'2f6fb3');s.dot(860,980,110,LIME,.35,8)
        for j in range(6):
            f=((u*.25+j/6)%1);s.dot(220+640*f,560+420*f,6,MINT,.8)
        tag(s,540,780,'gần như không có không khí',DIM,30)
    elif t=='mic0':
        s.bar(540,760,80,160,DIM,40);s.bar(540,900,20,120,DIM,4);s.foot('Micro: nơi âm thanh dừng lại')
    elif t=='chain':
        items=[('âm',SKY),('micro',ICE),('tín hiệu điện',MINT),('cao tần',SUN),('anten',OR)]
        for i,(txt,c) in enumerate(items):
            a=E(q*4-i*.6);tag(s,540,470+140*i,txt,c,40,360,a)
            if i:s.arrow(540,470+140*i-90,540,470+140*i-50,DIM,4,a,14)
    elif t=='antenna':
        s.bar(260,760,16,420,OR,6)
        for j in range(6):
            yy=760+180*sin(u*4)*(j-2.5)/3;s.dot(260,yy,7,W)
        for j in range(4):
            r=((u*100+j*110)%440)+20;s.dot(260,760,r,SKY,max(0,.5-r/880),4)
        s.foot('Điện tích dao động phát ra sóng điện từ')
    elif t in ('patch','EB','triad'):
        if t=='patch':
            for j in range(4):
                r=200+j*150;s.path([(120+r*cos(a),760+r*sin(a)) for a in [(-.55+i*.055) for i in range(21)]],SKY,3,.45)
            s.bar(800,760,260,420,MINT,20,.12);s.bar(800,760,260,420,MINT,20,.3)
            s.foot('Xa anten: xét một vùng nhỏ của mặt sóng')
        else:
            v=1 if t=='triad' else sin(u*2)
            s.arrow(540,760,540,760-220*v,EC,9);s.label('E',600,560,46,EC,80)
            s.arrow(540,760,540+170*v,760+110*v,BC,9,E(q*3) if t=='EB' else 1);s.label('B',740,900,46,BC,80)
            if t=='triad':
                s.arrow(540,760,820,760,W,9);s.label('hướng truyền',820,700,30,W,260)
                s.bar(560,740,22,22,DIM,2,.6);s.bar(580,770,22,22,DIM,2,.6)
                s.foot('Ba hướng vuông góc với nhau')
    elif t=='notpath':
        emwave(s,0,arrows=False);s.path([(200,520),(880,1000)],RED,8,.8)
        s.label('không phải đường bay của hạt',540,1060,34,RED,800)
    elif t=='frozen':emwave(s,0,curve=False)
    elif t=='probe':
        emwave(s,0,curve=False,a=.25)
        X=540;v=sin(.0157*(X-140)-u*2.4)
        s.path([(X,760),(X,760-150*v)],EC,9);s.path([(X,760),(X+.55*150*v*.7,760+.35*150*v*.7)],BC,9)
        s.bar(X,1000,60,60,SUN,10,.8);s.label('đầu dò',X,1070,28,SUN,200)
    elif t=='crest':
        ph=u*1.6;emwave(s,ph)
        Xc=140+((pi/2+ph)/.0157)%400
        s.halo(Xc,610,80,SUN,.6);s.dot(Xc,610,12,SUN)
        s.foot('Đỉnh sóng tiến về phía trước')
    elif t=='speed':emwave(s,u*2.4);tag(s,540,1080,'c ≈ 300 000 km/s',SUN,40)
    elif t=='lambda':
        emwave(s,0)
        x1=140+(pi/2)/.0157;x2=x1+400
        s.path([(x1,560),(x2,560)],SUN,5);s.path([(x1,540),(x1,580)],SUN,5);s.path([(x2,540),(x2,580)],SUN,5)
        s.label('bước sóng ≈ 3 m',(x1+x2)/2,510,40,SUN,300)
        s.math(r'\lambda=\frac{c}{f}=\frac{3\times10^{8}}{10^{8}}',56,1080)
    elif t=='receive':
        s.bar(820,700,16,360,OR,6)
        for j in range(5):s.dot(820,700+120*sin(u*4+j),7,W)
        emwave(s,u*2.4,140,760,y=700,A=90,n=14)
        s.bar(820,1020,160,100,'3b4a5c',16);s.label('loa',820,1020,30,ICE,100)
        for r in (60,110,160):s.dot(820,1020,r,SKY,.25,3)
    elif t=='silence':
        s.bar(130,760,200,500,OR,30,.18);s.label('có âm',130,760,32,OR,180)
        s.bar(950,760,200,500,OR,30,.18);s.label('có âm',950,760,32,OR,180)
        s.label('im lặng',540,760,40,DIM,300)
        for j in range(8):
            f=((u*.3+j/8)%1);s.dot(230+620*f,700+30*sin(f*12),6,MINT)
        s.foot('Thông tin đi qua, tiếng nói được tạo lại')
