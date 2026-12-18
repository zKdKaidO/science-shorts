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


# ---------- 027 • Không khí trong căn phòng ----------
BG=2
def iso(x,y,z,cx=540,cy=800,k=1):
    # trục: x sang phải-xuống, y sang trái-xuống, z lên
    return cx+(x-y)*62*k, cy+(x+y)*34*k-z*70*k
def box(s,X0,X1,Y0,Y1,Z0,Z1,c,a=.25,edge=ICE,ea=.8,k=1,cy=800,n=14):
    P=lambda x,y,z:iso(x,y,z,cy=cy,k=k)
    # mặt trên và hai mặt trước bằng các dải mờ
    for i in range(n):
        f=i/max(1,n-1)
        s.path([P(X0,Y0+(Y1-Y0)*f,Z1),P(X1,Y0+(Y1-Y0)*f,Z1)],c,14*k,a*.55)
        s.path([P(X1,Y0+(Y1-Y0)*f,Z0),P(X1,Y0+(Y1-Y0)*f,Z1)],c,14*k,a*.45)
        s.path([P(X0+(X1-X0)*f,Y1,Z0),P(X0+(X1-X0)*f,Y1,Z1)],c,14*k,a*.4)
    for a_,b_ in [((X0,Y0,Z1),(X1,Y0,Z1)),((X1,Y0,Z1),(X1,Y1,Z1)),((X1,Y1,Z1),(X0,Y1,Z1)),((X0,Y1,Z1),(X0,Y0,Z1)),
                 ((X1,Y0,Z0),(X1,Y1,Z0)),((X1,Y1,Z0),(X0,Y1,Z0)),((X1,Y0,Z0),(X1,Y0,Z1)),((X1,Y1,Z0),(X1,Y1,Z1)),((X0,Y1,Z0),(X0,Y1,Z1))]:
        s.path([P(*a_),P(*b_)],edge,4,ea)
def room(s,fill=0,cube=None,dots=True,k=1,cy=800):
    P=lambda x,y,z:iso(x,y,z,cy=cy,k=k)
    # sàn và hai tường sau
    for i in range(6):
        s.path([P(i,0,0),P(i,4,0)],DIM,3,.35);
    for j in range(5):
        s.path([P(0,j,0),P(5,j,0)],DIM,3,.35)
    s.path([P(0,0,0),P(0,0,3)],ICE,5,.8);s.path([P(0,0,3),P(5,0,3)],ICE,4,.5);s.path([P(0,0,3),P(0,4,3)],ICE,4,.5)
    s.path([P(5,0,0),P(5,0,3)],ICE,4,.5);s.path([P(0,4,0),P(0,4,3)],ICE,4,.5)
    s.path([P(0,0,0),P(5,0,0)],ICE,4,.6);s.path([P(0,0,0),P(0,4,0)],ICE,4,.6)
    if dots:
        for j in range(70):
            x=(j*.731+s.u*.05*(1+j%3))%5;y=(j*.389+s.u*.04)%4;z=(j*.523+.2*sin(s.u*.7+j))%3
            X,Y=P(x,y,z);s.dot(X,Y,4,CY,.55)
    if fill:box(s,0,5,0,4,0,3*fill,CY,.28,CY,.5,k,cy)
    if cube:box(s,*cube,SUN,.5,SUN,1,k,cy)
def scale(s,x,y,txt,c=SUN,f=1):
    s.bar(x,y+60,320,40,'2a3d52',12);s.bar(x,y+30,40,60,DIM,6);s.bar(x,y,360,26,ICE,10)
    s.bar(x,y+120,420,90,'0b1a2a',20);lcd(s,x,y+120,txt,300,c)
def DRAW(s,t,q):
    u=s.u
    if t=='room':
        room(s,0,dots=True)
        s.foot('Một căn phòng trống')
    elif t=='guesses':
        room(s,0,k=.7,cy=600)
        for i,(txt,c) in enumerate([('vài gam',CY),('vài kg',MINT),('cỡ một người',SUN)]):
            f=E((q-.05-i*.18)*3);tag(s,220+320*i,1000,txt,c,36,290,a=f)
    elif t=='dims':
        f=E(q*1.5);room(s,0)
        P=lambda x,y,z:iso(x,y,z)
        X,Y=P(5,4.6,0);s.label('5 m',*P(2.5,4.7,0),40,SUN,120)
        s.label('4 m',*P(5.6,2,0),40,SUN,120);s.label('3 m',*P(-.5,0,1.5),40,SUN,120)
        s.foot('Không khí khô, 27 °C, 100 kPa')
    elif t=='vol60':
        room(s,E(q*1.5),dots=True)
        tag(s,540,470,'4 × 5 × 3 = 60 m³',SUN,44)
    elif t=='dense':
        for i,(x,n) in enumerate([(330,14),(750,40)]):
            s.bar(x,760,330,330,'0b1a2a',20,.7);particles(s,x-150,610,x+150,910,CY if i==0 else OR,n,1,8,i)
            s.path([(x-165,595),(x+165,595),(x+165,925),(x-165,925),(x-165,595)],DIM,10)
        s.label('Ít phân tử',330,990,36,CY,300);s.label('Nhiều phân tử',750,990,36,OR,300)
        s.foot('Cùng thể tích, tùy áp suất và nhiệt độ')
    elif t in ('eqn','eqn2'):
        s.card(540,740,820,420)
        s.math(r'pV=nRT',110,y=740)
        if t=='eqn2':
            f=ramp(q*3)
            for lab,x,c in [('áp suất × thể tích',330,CY),('số mol × R × T',750,SUN)]:
                s.label(lab,x,880,34,c,340,E(f))
        s.foot('Phương trình trạng thái khí lí tưởng')
    elif t=='nm':
        s.card(540,740,820,420)
        s.math(r'm=n\,M',110,y=740)
        s.foot('Số mol × khối lượng một mol')
    elif t in ('calc1','calc2'):
        rows=[('p','100 000 Pa'),('V','60 m³'),('pV','6 000 000'),('R × T','8,31 × 300')]
        table(s,['Đại lượng','Giá trị'],rows,4*E(q*2.4) if t=='calc1' else 4,520,None,[260,420])
        if t=='calc2':s.math(r'n=\frac{6\,000\,000}{8{,}31\times300}\approx 2400\ \mathrm{mol}',56)
    elif t=='mol':
        for i in range(12):
            x=260+(i%6)*112;y=640+(i//6)*150
            s.ell(x,y,44,56,'fff1d6');s.ell(x-12,y-18,12,9,W,.7)
        s.label('1 tá = 12',540,520,44,SUN,400)
        s.foot('1 mol: đếm theo nhóm cực nhiều hạt')
    elif t=='air':
        bars(s,[('Nitrogen','≈ 78 %',CY,.78),('Oxygen','≈ 21 %',MINT,.21),('Khí khác','≈ 1 %',VIO,.03)],q)
        s.foot('Mỗi mol không khí khô ≈ 29 g')
    elif t=='kg70':
        f=E(q*1.4)
        scale(s,540,780,'%d kg'%round(70*f))
        s.math(r'2400\times 29\ \mathrm{g}\approx 70\ \mathrm{kg}',58,y=560)
    elif t=='walk':
        room(s,0,k=.9,cy=780)
        X=380+260*tri(u*.08)
        for j in range(14):
            a=j*tau/14+u
            s.dot(X+90*cos(a),760+150*sin(a),5,CY,.6)
        s.ell(X,700,34,38,'f2c7a8');s.bar(X,800,80,150,'5a7bb0',38);s.bar(X,905,64,70,'34507d',24)
        s.foot('Không khí len quanh người')
    elif t=='cube':
        room(s,0,cube=(2,3,1.5,2.5,0,1),dots=True)
        tag(s,540,470,'1 m³ ≈ 1,16 kg',SUN,44)
    elif t=='cubes60':
        n=int(1+59*E(q*1.3))
        cubes=[(x,y,z) for z in range(3) for y in range(4) for x in range(5)][:n]
        room(s,0,dots=False)
        for (x,y,z) in cubes:box(s,x,x+1,y,y+1,z,z+1,SUN,.2,SUN,.45,n=3)
        tag(s,540,470,'%d m³'%n,SUN,44)
