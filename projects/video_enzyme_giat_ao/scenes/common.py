
"""Hoạt hình khoa học. Hình và số đo được tính từ thời gian cảnh."""
from math import pi, sin, cos, sqrt, atan2, tau
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from core import engine as e
from core.the_chu import phu_de,phu_de_in
from core.hoat_hinh import in_out_cubic
HERE=Path(__file__).resolve().parents[1]
F=str(e.ROOT/'assets/fonts/BeVietnamPro-ExtraBold.ttf')
INK='10283e'; MINT='66f5d4'; ICE='e5f6ff'; SUN='ffd47e'; RED='ff6765'; SKY='72c6ff'; VIO='cca2ff'
@lru_cache(None)
def rgb(c):return tuple(bytes.fromhex(c))
@lru_cache(None)
def col(c):return tuple((v/255)**2.15 for v in rgb(c))
def E(v):return in_out_cubic(min(1,max(0,v)))
def ramp(v):return max(0,min(1,v))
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
from core.cong_thuc import draw_formula
from math import exp
W='f5fbff';CY='56dbff';OR='ff9950';NAV='10233b';DIM='9abed4'
@lru_cache(None)
def sprite(k):
    y,x=np.mgrid[-1:1:220j,-1:1:220j].astype('f')
    return bitmap(np.ones((*x.shape,3))*255,np.exp(-6*(x*x+y*y)))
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
    def path(self,pts,c=ICE,w=4,a=1):
        p=self.pt(*pts[0])
        for q in pts[1:]:
            v=self.pt(*q);e.line(self.im,p,v,col(c),self.z*w,self.a*a);p=v
    def bar(self,x,y,w,h,c,r=12,a=1,rot=0):
        self.im.put(e.RECT,*self.pt(x,y),w*self.z/2,h*self.z/2,col(c),self.a*a,angle=rot,z=r*self.z)
    def label(self,txt,x,y,n=40,c=ICE,maxw=800,a=1,font=F):
        if any(ch in txt for ch in 'Δ×→≈⁺⁻−₂₁₀₃↔↓↑₄α°θλ∝÷∥'):font=str(e.ROOT/'assets/fonts/Inter-Bold.otf')
        im=e.text(txt,font,n,rgb(c));tw,th=e.size_of(im)
        e.blit(self.im,im,*self.pt(x,y),self.a*a,self.z*min(1,maxw/tw))
    def arrow(self,x,y,X,Y,c=SUN,w=6,a=1):
        th=atan2(Y-y,X-x)
        self.path([(x,y),(X,Y)],c,w,a)
        for t in [th+.55,th-.55]:self.path([(X,Y),(X-24*cos(t),Y-24*sin(t))],c,w,a)
    def oval(self,x,y,w,h,c,a=1):
        self.pic(asset("oval"),x,y,w*2,a=a,ratio=h/w,tint=c)
    def flow(self,x,y,X,Y,c,count=6,speed=1):
        self.arrow(x,y,X,Y,c,5,.55)
        for j in range(count):
            f=(self.u*speed*.41+j/count)%1
            self.dot(x+(X-x)*f,y+(Y-y)*f,6,c)
    def foot(self,msg,c=MINT):
        self.label(msg,540,1138,46,c,788)
    def math(self,tex,n=60):
        draw_formula(self.im,tex,540,1159,box=(140,1067,940,1241),size=n,color='#ffe2a6',alpha=self.a)
    def item(self,name,x,y,w,rot=0,a=1):
        self.pic(asset(name),x,y,w,rot,a)
    def num(self,num,x,y,c=MINT,n=64):
        self.label(num,x,y,n,c,745)
def ground(img,u,episode,k):
    s=Stage(img,u)
    s.pic(back([1,0,3,0,2,3,4,1,2,4][episode-1]),540,960,1084)
    for i in range(24):
        x=(i*377+u*(5+i%8)+19*sin(i+u*.33))%1160-40
        y=(i*339-8*u+24*cos(i))%2020-50
        s.dot(x,y,1+i%3,ICE,.07+.06*sin(.72*u+i))
    s.bar(540,245,404,48,'0e2033',24,.8)
    s.label('KHOA HỌC QUANH TA',540,245,24,MINT,377)
    for j in range(6):
        s.bar(340+j*80,1490,65,5,MINT if j<k-1 else DIM,2,1 if j<k-1 else .25)
    return s
def play(img,u,D,episode,k,shots):
    bg=ground(img,u,episode,k)
    bg.bar(340+(k-1)*80,1490,max(.1,65*u/D),5,SUN,2)
    for j,(at,kind,txt) in enumerate(shots):
        end=shots[j+1][0] if j+1<len(shots) else D
        if u<at-.19 or u>end+.19: continue
        q=ramp((u-at)/max(.01,end-at))
        a=(E((u-at+.19)/.38) if j else 1)*(1-E((u-end+.19)/.38) if j+1<len(shots) else 1)
        head=Stage(img,u,max(0,2*a-1))
        head.label(txt,540,340,61,W,844)
        scene=Stage(img,u,E((a-.34)/.66),.945+.083*E(q) if (k+j)%2 else 1.014-.062*E(q),5*sin(u*.51),18*(1-a))
        scene.d=end-at
        DRAW[kind](scene,int(kind.lstrip('abcdefghijklmnopqrstuvwxyz')),q)
    return 0.
@lru_cache(None)
def asset(name):
    # Các lớp minh hoạ được vẽ một lần ở độ phân giải cao.
    im=Image.new('RGBA',(1000,1000));d=ImageDraw.Draw(im)
    d.ellipse((2,2,998,998),fill='white')
    return im

@lru_cache(6)
def photo(name,box=None):
    from PIL import ImageOps
    with Image.open(HERE/'assets'/name) as im:
        im=ImageOps.exif_transpose(im)
        if box:im=im.crop(box)
        im.thumbnail((1440,1440),Image.Resampling.LANCZOS)
        return im.convert('RGBA')

def cite(s,msg,y=1035):
    s.label(msg,540,y,27,DIM,800)
def arc(s,x,y,a,b,c,w=5,lo=0,hi=tau,alpha=1,n=56):
    s.path([(x+a*cos(lo+(hi-lo)*i/n),y+b*sin(lo+(hi-lo)*i/n)) for i in range(n+1)],c,w,alpha)
def orb(s,x,y,r,c,lit=1):
    s.dot(x,y,r,c)
    s.dot(x+r*.085,y+r*.095,r*.91,'101225',.15*lit)
    s.dot(x-r*.25,y-r*.25,r*.65,W,.11*lit)
    s.dot(x-r*.35,y-r*.42,r*.21,W,.58*lit)
def pin(s,x,y,tx,ty,label,c=SUN):
    s.path([(x,y),(tx,ty+30)],c,3)
    s.dot(x,y,8,c)
    s.label(label,tx,ty,36,c,332)
def wave(s,x,y,w,c,amp=14):
    s.path([(x+v*w/64,y+amp*sin(v*.24+s.u*2)) for v in range(65)],c,6)
def pair(s,a,b):
    for x,t,c in [(335,a,CY),(745,b,SUN)]:s.label(t,x,493,39,c,380)
def mark(s,x,y,text,c=MINT,n=40):
    s.bar(x,y,315,74,NAV,29,.95);s.label(text,x,y,n,c,290)


def wash(s,n,q):
    u=s.u
    def cloth(x,y,w,stain):
        s.bar(x+8,y+13,w,w*.67,INK,22)
        s.bar(x,y,w,w*.67,'f3eddc',22)
        for i in range(1,17):
            s.path([(x-w*.47+w*.94*i/17,y-w*.3),(x-w*.47+w*.94*i/17,y+w*.3)],'b89984',2,.27)
            s.path([(x-w*.46,y-w*.31+w*.62*i/17),(x+w*.46,y-w*.31+w*.62*i/17)],'aa8274',2,.22)
        for j in range(7):
            s.oval(x+w*.085*sin(j*8),y+w*.05*cos(j*9),w*.13,w*.091,'df9633',stain*.59)
    if n<4:
        if n==0:
            pair(s,'Nước ấm','Nước mát')
            for x,c in [(330,OR),(750,CY)]:
                cloth(x,724,354,1-.94*E(q*1.7))
                for i in range(14):
                    f=(u*.43+i*.213)%1;s.dot(x+145*sin(i*2.16+f),900-313*f,7+11*f,c,1-f,3)
            s.foot('Tình huống giả định',SUN)
        elif n==1:
            s.oval(540,801,328,158,'128fba',.7)
            for i in range(26):
                a=i*3.81+u*.5;orb(s,540+(72+10*(i%21))*cos(a),790+115*sin(a),14+i%13,MINT if i%4 else SUN)
            s.label('?',540,575,145,SUN)
            s.foot('Cùng loại vải • khác bột giặt')
        else:
            for j in range(4):
                x=355+j%2*370;y=654+j//2*279;cloth(x,y,315,E(q*3-j*.37) if n==2 else 1)
                s.label(['Mát','Ấm'][j//2]+('  + enzyme' if j%2 else '  •  đối chứng'),x,y+137,31,MINT if j%2 else ICE,330)
            s.foot('Cùng lượng lòng trắng trứng' if n==2 else 'Cùng thời gian • để khô rồi so')
    elif n in (4,5,6,7):
        for j in range(3):
            for i in range(10):
                y=910+j*39+i*3;s.path([(x,y+13*sin(.02*x+j+i*.05)) for x in range(145,946,22)],['bdac94','b9d7ee','e8f5fe'][j],6,.75)
        p=E((q-.27)*1.65) if n==6 else 1 if n==7 else 0
        points=[]
        for j in range(17):
            y=766+36*sin(j*.84+u*.73)
            x=204+42*j
            if n==4:y+=65*sin(j*.4)+q*45
            if n>=6:
                x+=p*(j//6-1)*70
                y-=p*(j//6%2)*126
                if n==7:y-=q*(103+42*sin(j//6));x+=q*78
            if points and (j%6 or p<.18):s.path([points[-1],(x,y)],SUN,11)
            points.append((x,y));orb(s,x,y,20,SUN)
        if n in (6,7):
            x=438+253*p;y=527+112*sin(pi*q) if n==6 else 908
            for j in range(7):s.dot(x+53*cos(j*.65+2.75),y+53*sin(j*.65+2.75),46,MINT)
            s.label('Enzyme',x,y-115,36,MINT)
        if n==5:pin(s,537,754,620,525,'Liên kết')
        if n==7:s.flow(190,461,850,461,CY)
        s.foot(['Phóng đại sợi vải','Chuỗi protein','Cắt chuỗi dài','Nước cuốn mảnh nhỏ đi'][n-4])
    elif n==8:
        for x,y,r,c in [(540,718,155,MINT),(334,722,75,'1a9ab8'),(754,669,71,'3d8fb9')]:
            for j in range(9):
                a=j*.68+.54*u;orb(s,x+r*.61*cos(a),y+r*.55*sin(a),r*.39,c)
        s.label('Hoạt động ở nhiệt độ thấp',540,474,43,CY)
        s.label('Ổn định trong bột giặt',540,991,43,SUN)
    elif n==9:
        pair(s,'Protein','Chất béo')
        for j in range(15):
            a=u*.43+.57*j;orb(s,340+103*cos(a),756+60*sin(a)+6*j,23,MINT)
        for j in range(3):
            for i in range(9):orb(s,687+j*57+14*sin(i*3+u),627+34*i,19,SUN)
        s.foot('Khác cấu trúc • khác enzyme')
    else:
        s.halo(540,755,366,CY,.31)
        if n==10:
            s.label('Q = m c ΔT',540,525,76,CY)
            s.label('m ≈ 10 kg     ΔT = 20 °C',540,672,52,ICE)
            s.label('c ≈ 4 200 J/(kg·K)',540,762,50,ICE)
            s.label('10 × 4 200 × 20',540,910,63,SUN,770,E(q*3))
            s.foot('Q ≈ 840 000 J',SUN)
        else:
            s.label('Q ≈ 840 000 J',540,535,68,SUN)
            s.bar(540,770,705,348,NAV,46)
            s.label('10 kg nước',540,694,44,CY)
            s.label('+20 °C',540,809,80,OR)
            s.bar(540,887,516,14,'294052',7)
            w=511*E(q*2)+2;s.bar(284+w/2,887,w,13,SUN,6)
            s.label('Chỉ tính nhiệt nước nhận',540,1000,39,DIM)
            s.foot('Giảm đun nóng khi giặt mát')

DRAW={'wash0':wash, 'wash1':wash, 'wash2':wash, 'wash3':wash, 'wash4':wash, 'wash5':wash, 'wash6':wash, 'wash7':wash, 'wash8':wash, 'wash9':wash, 'wash10':wash, 'wash11':wash}
