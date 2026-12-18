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

def face(s,x,y,r,c,v,name):
    s.halo(x,y,r*1.72,c,.19)
    s.dot(x,y,r+13,INK)
    s.dot(x,y,r+4,'0c1f37')
    arc(s,x,y,r*.87,r*.87,.81*pi,2.19*pi,GRAY,6,.4)
    arc(s,x,y,r*.87,r*.87,.81*pi,(.81+1.38*v)*pi,c,8)
    for l in range(11):
        a=pi*(.81+l*.138)
        s.path([(x+r*h*cos(a),y+r*h*sin(a)) for h in [.7,.8]],ICE,4)
    th=pi*(.81+1.38*v)
    s.path([(x,y),(x+r*.645*cos(th),y+r*.645*sin(th))],c,8)
    s.dot(x,y,14,c)
    s.label(name,x,y+r*.58,int(.34*r),c,1.61*r)
def capsule(s,x,y):
    s.halo(x,y,171,OR,.25)
    s.bar(x,y,142,188,SUN,32)
    s.bar(x,y-95,122,43,GRAY)
    s.bar(x,y,125,110,NAV,18)
    nucleus(s,x,y,43,5,6,.31*s.u)
def human(s,x,y):
    s.dot(x,y-139,47,SKY,.8)
    s.bar(x,y-4,105,158,SKY,36,.81)
    for side in [-1,1]:
        s.bar(x+side*30,y+128,42,158,SKY,17,.8)
        s.bar(x+side*79,y-1,34,151,SKY,17,.8)
def block(s,x,y,value,part):
    c=CY
    s.bar(x,y,232,222,NAV,33)
    h=203*part
    s.bar(x,y+101-h/2,214,h,mix(INK,c,.53),23)
    s.bar(x,y+101-h,180,4,MINT,2)
    s.label(value,x,y+41 if part<.76 else y,47,W,210)
    s.label('1 kg',x,y+163,37,ICE)
def illustrate(s,k,j,t,q,u,D):
    if (k==1 and not j) or (k==6 and not j):
        capsule(s,308,715)
        s.path([(382,698),(483,794),(535,794)],GRAY,4)
        s.card(687,784,345,210)
        tip(s,683,744,'Hoạt độ',GRAY,35,301)
        s.label('1 000 Bq',686,829,58,SUN,304)
        ring(s,308,715,153+10*sin(u*3),SUN,.3)
    elif k==1:
        capsule(s,227,744);human(s,813,751)
        pill(s,247,494,'1 000 Bq',SUN,244)
        pill(s,815,494,'? Sv',CY,200)
        if j==2:
            s.label('?',518,755,124,MINT)
            s.arrow(347,749,438,749,SKY)
            s.arrow(592,749,685,749,SKY)
            tip(s,521,970,'Thiếu dữ kiện',W)
        else:
            if j==3:
                s.bar(507,763,42,305,GRAY,10,.5)
                tip(s,514,991,'Vật liệu',GRAY)
            for h in range(4):
                f=(u*.4+h*.25)%1
                x=318+(725-318)*f
                if not (j==3 and h%2 and x>500):
                    spot(s,x,718+(h-1.5)*86*f,SUN,9)
    elif k==2:
        face(s,692,711,191,SUN,.28+.39*E((u-6)/1.4)+.036*sin(u*6),'Bq')
        capsule(s,292,717)
        for i in range(5):
            a=i*tau/5
            r=50+((u*1.2+i*.72)%1)*116
            spot(s,292+r*cos(a),717+r*sin(a),OR,8)
        tip(s,299,958,'Phân rã',SUN)
        tip(s,697,958,'Hoạt độ',ICE)
        tip(s,540,490,'Kim chỉ minh họa',GRAY,28)
    elif k==3:
        capsule(s,211,755)
        s.bar(700,736,162,365,SKY,38,.31)
        tip(s,700,969,'Mô',CY)
        if j<=1:
            for z,(X,Y) in enumerate([(483,464),(494,831),(690,616),(679,781)]):
                s.flow(289,724,X,Y,OR if z==1 else SUN,3,.71+z*.25)
            s.bar(508,840,32,174,GRAY)
            tip(s,474,975,'Vật liệu',GRAY,30,224)
        else:
            for z in range(3):
                f=(u*.44+z/3)%1
                X=297+621*f
                if X<683:spot(s,X,745,SUN,16)
                else:
                    spot(s,X,745-(X-683)*.57,SUN,9)
                    spot(s,683+(X-683)*.18,745+(X-683)*.49,CY,13,1-(X-683)/235)
            s.path([(294,745),(683,745),(919,611)],SUN,4,.56)
            s.halo(687,754,98,CY,.48+.28*sin(8*u))
            tip(s,488,530,'Năng lượng truyền vào mô',CY,35,614)
            s.arrow(520,570,673,715,CY,4)
            tip(s,871,540,'Đi tiếp',SUN,29,160)
    elif k==4:
        if j<=1:
            face(s,540,725,197,CY,.41+.1*sin(u),'Gy')
            pill(s,540,984,'Liều hấp thụ',CY,370)
        else:
            pair=j>=3
            pill(s,540,517,'Tổng cộng 1 J',SUN,372)
            for i,x in enumerate([357,723] if pair else [540]):
                s.arrow(540,561,x,635,SUN,5)
                block(s,x,768,'0,5 J' if pair else '1 J',(.5 if pair else 1)*E(t/.72) if j!=4 else .5)
    elif k==5:
        if j<2:
            for h,x in enumerate([319,733]):
                s.bar(x,820,270,171,INK,32)
                s.bar(x,820,253,144,CY,23,.41)
                for z in range(3):
                    for w in range(2):
                        ring(s,x-82+82*z,790+w*60,26,CY,.74)
                if not h:
                    for i in range(3):spot(s,x,517+((u*.63+i/3)%1)*247,OR,14)
                else:photon(s,x,508,x,767,MINT,u*5)
                tip(s,x,966,['Hạt alpha','Photon'][h],OR if not h else MINT,36)
            tip(s,540,480,'Hai loại bức xạ',ICE)
        else:
            for z,(key,exp1,clr) in enumerate([('Liều hấp thụ','Gy',CY),('Liều tương đương','Sv',MINT),('Liều hiệu dụng','Sv',VIO)]):
                if z==2 and j==2:continue
                y=537+205*z
                s.card(540,y,745,118)
                s.label(key,450,y,40,clr,497)
                pill(s,802,y,exp1,clr,139,80,42)
            for h in range(1 if j==2 else 2):
                y=639+205*h
                s.arrow(248,y-33,248,y+33,SKY,4)
                tip(s,559,y,['Xét loại bức xạ','Xét thêm từng mô'][h],GRAY,30,475)
    else:
        if j==1:
            for h,(name,c) in enumerate(zip(['Đồng vị','Đường phơi nhiễm','Khoảng cách','Thời gian'],[SUN,OR,MINT,CY])):
                y=519+138*h
                s.card(540,y,657,106)
                s.dot(280,y,11,c)
                s.label(name,566,y,39,c,483)
        else:
            for i,(unit,c,txt) in enumerate([('Bq',SUN,'Hoạt độ'),('Gy',CY,'Liều hấp thụ'),('Sv',MINT,'Liều hiệu dụng')]):
                x=263+i*275
                face(s,x,726,110,c,.28+.23*i+.04*sin(u*3),unit)
                s.label(txt,x,916,31,c,253)
            tip(s,540,495,'Minh họa đơn vị',GRAY,30)
