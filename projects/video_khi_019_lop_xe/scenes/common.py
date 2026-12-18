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


# ---------- 019 • Lốp xe báo áp suất cao hơn ----------
BG=0
def tire(s,x,y,r,c=SKY,hot=0,spin=0):
    if hot:s.halo(x,y,r*1.6,OR,.45*hot)
    s.dot(x,y,r,'0b141d');s.dot(x,y,r,'2a3440',1,r*.12)
    for j in range(16):
        a=j*tau/16+spin;s.path([(x+r*.86*cos(a),y+r*.86*sin(a)),(x+r*1.0*cos(a+.1),y+r*1.0*sin(a+.1))],'4b5866',5)
    s.dot(x,y,r*.6,'556e83');s.dot(x,y,r*.52,'172939')
    for j in range(5):
        a=j*tau/5+spin;s.path([(x,y),(x+r*.5*cos(a),y+r*.5*sin(a))],DIM,8)
    s.dot(x,y,r*.14,ICE)
def rigid(s,x,y,w,h,c,speed=1,n=30,bath=None,hits=False):
    if bath:s.bar(x,y,w+170,h+150,bath,30,.3)
    s.halo(x,y,max(w,h)*.7,c,.2)
    s.bar(x,y,w,h,c,18,.12)
    particles(s,x-w/2+14,y-h/2+14,x+w/2-14,y+h/2-14,c,n,speed)
    s.path([(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2),(x-w/2,y-h/2)],DIM,16)
    s.path([(x-w/2+6,y-h/2+6),(x+w/2-6,y-h/2+6)],W,4,.4)
def DRAW(s,t,q):
    u=s.u
    if t in ('tires','tires_up'):
        f=E(q*1.6) if t=='tires_up' else 0
        for i,(x,y) in enumerate([(320,560),(760,560),(320,900),(760,900)]):
            tire(s,x,y,120,hot=f,spin=u*(3 if t=='tires_up' else 0))
            v=2.0+(.3+.02*(i%2))*f
            tag(s,x,y+160,('%.1f bar'%v).replace('.',','),RED if f>.5 else MINT,36,190)
        s.foot('Sau chặng dài, cả bốn số đều tăng' if f else 'Buổi sáng: bốn lốp khá đều nhau')
    elif t in ('rigid','rigid_bath'):
        f=E(q*1.3) if t=='rigid_bath' else 0
        c=mix(CY,OR,f)
        rigid(s,430,760,420,420,c,1+.6*f,bath=mix('2f86c9','d96a3a',f) if t=='rigid_bath' else None)
        thermo(s,780,930,330,.35+.4*f,'%d K'%(300+30*f),RED)
        lcd(s,820,520,('%.0f kPa'%(300*(1+.1*f))),250,MINT,'p tuyệt đối')
        s.foot('Thể tích cố định, lượng khí giữ kín' if t=='rigid' else 'Đi qua các bể nước ấm dần')
    elif t=='ptchart':
        pts=[(i/5,.55+.4*i/5) for i in range(6)]
        chart(s,[(pts,OR,E(q*1.5))],[(0,'300'),(1,'330')],[(.55,'300'),(.95,'330')],'T (K)','p (kPa)',[(p,SUN) for p in pts[:1+int(5*ramp(q*1.5))]])
        s.foot('Mỗi lần đợi đủ lâu: một cặp số mới')
    elif t in ('onehit','hothits'):
        hot=t=='hothits'
        c=OR if hot else CY
        rigid(s,540,760,640,440,c,1.6 if hot else .7,n=(26 if hot else 0))
        # một phân tử được theo dõi riêng
        sp=1.9 if hot else 1
        X=230+580*tri(u*.35*sp);Y=760+150*sin(u*.8)
        s.halo(X,Y,70,SUN,.5);s.dot(X,Y,18,SUN);s.dot(X-5,Y-6,6,W)
        edge=tri(u*.35*sp)
        if edge>.96:
            s.arrow(870,Y,870+70*(2 if hot else 1),Y,RED,7)
        s.foot('Nhanh hơn: va thường hơn, mạnh hơn' if hot else 'Bật ngược: truyền xung lượng cho thành')
    elif t=='temps':
        f=E(q*1.4)
        thermo(s,330,930,380,.45,'300 K',CY);s.label('27 °C',330,1000,34,DIM,160)
        thermo(s,750,930,380,.45+.3*f,'330 K',RED);s.label('57 °C',750,1000,34,DIM,160)
        s.arrow(420,720,660,720,SUN,6,f)
    elif t=='iso':
        bars(s,[('T tuyệt đối','+10 %',RED,.9),('p tuyệt đối','+10 %',SUN,.9)],q)
        s.math(r'\frac{p}{T}=\mathrm{const}')
    elif t=='hidden':
        lcd(s,330,600,'300 kPa',300,MINT,'Buổi sáng')
        lcd(s,750,600,'? ? ?' if q<.6 else '330 kPa',300,SUN,'Sau chặng')
        s.math(r'p_2=p_1\times\frac{330}{300}')
    elif t in ('gauge2','abs','back2'):
        # cột áp suất: phần khí quyển và phần dư
        base=1;dd=2 if t!='back2' else 2.3
        f=E(q*1.5)
        X,Y0,k=380,1010,150
        s.card(540,740,840,640)
        atm_a=1 if t!='gauge2' else .35
        s.bar(X,Y0-k*base/2,170,k*base,CY,10,.75*atm_a);s.label('1 bar khí quyển',X+250,Y0-k*base/2,34,CY,300,atm_a)
        h2=k*(dd if t!='back2' else 2+.3*f)
        s.bar(X,Y0-k*base-h2/2,170,h2,OR,10,.85)
        s.label(('%.1f bar dư'%(dd if t!='back2' else 2+.3*f)).replace('.',','),X+250,Y0-k*base-h2/2,34,OR,300)
        if t=='abs':tag(s,X,Y0-k*(base+dd)-60,'3 bar tuyệt đối',SUN,36)
        if t=='back2':tag(s,X,Y0-k*(base+2.3)-60,'3,3 − 1 = 2,3',SUN,36)
        if t=='gauge2':s.foot('Áp kế đo so với không khí ngoài trời')
    elif t=='wrong':
        bars(s,[('2 × 1,1','2,2 bar',RED,.73),('(3 × 1,1) − 1','2,3 bar',MINT,.77)],q)
        tag(s,540,1110,'Nhân áp suất dư là sai',RED,38)
    elif t=='flex':
        sq=.08*abs(sin(u*3))
        tire(s,540,700,230,hot=.6+.2*sin(u*2),spin=u*2)
        s.bar(540,940,900,20,'4b5866',8)
        s.foot('Biến dạng lặp lại cũng làm lốp ấm lên')
    elif t=='zeroline':
        lcd(s,330,620,'2,3 bar',300,MINT,'Áp suất dư')
        lcd(s,750,620,'3,3 bar',300,SUN,'Tuyệt đối')
        thermo(s,540,1000,230,.6,'',RED)
        s.foot('Nhớ vạch số 0 của đồng hồ')
