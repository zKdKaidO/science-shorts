
"""Hoạt hình thí nghiệm nhiệt học. Hình và số đo được tính từ thời gian cảnh."""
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
        if any(ch in txt for ch in 'Δε→⁺⁻'):font=str(e.ROOT/'assets/fonts/Inter-Bold.otf')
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
    s.pic(back([0,1,1,3,4,3,0,4,2,1,3,0,2][episode-1]),540,960,1084)
    for i in range(24):
        x=(i*377+u*(5+i%8)+19*sin(i+u*.33))%1160-40
        y=(i*339-8*u+24*cos(i))%2020-50
        s.dot(x,y,1+i%3,ICE,.07+.06*sin(.72*u+i))
    s.bar(540,245,353,48,'0e2033',24,.8)
    s.label('VẬT LÍ 12   ·   NHIỆT HỌC',540,245,24,MINT,377)
    for j in range(9):
        s.bar(300+j*60,1490,49,5,MINT if j<k-1 else DIM,2,1 if j<k-1 else .25)
    return s
def play(img,u,D,episode,k,shots):
    bg=ground(img,u,episode,k)
    bg.bar(300+(k-1)*60,1490,max(.1,49*u/D),5,SUN,2)
    for j,(at,kind,txt) in enumerate(shots):
        end=shots[j+1][0] if j+1<len(shots) else D
        if u<at-.19 or u>end+.19: continue
        q=ramp((u-at)/max(.01,end-at))
        a=(E((u-at+.19)/.38) if j else 1)*(1-E((u-end+.19)/.38) if j+1<len(shots) else 1)
        head=Stage(img,u,max(0,2*a-1))
        head.label(txt,540,340,61,W,844)
        scene=Stage(img,u,a,.945+.083*E(q) if (k+j)%2 else 1.014-.062*E(q),5*sin(u*.51),18*(1-a))
        DRAW[kind](scene,kind,q)
    return 0.
@lru_cache(None)
def asset(name):
    # Các lớp minh hoạ được vẽ một lần ở độ phân giải cao.
    im=Image.new('RGBA',(1000,1000));d=ImageDraw.Draw(im)
    def poly(ps,c): d.polygon(ps,fill='#'+c)
    def oval(x,y,w,h,c,outline=None,b=5):d.ellipse((x-w,y-h,x+w,y+h),fill='#'+c,outline='#'+outline if outline else None,width=b)
    def rect(x,y,w,h,c,r=20):d.rounded_rectangle((x,y,x+w,y+h),fill='#'+c,radius=r)
    def path(ps,c,b):d.line(ps,'#'+c,b,joint='curve')
    def bez(s):
        pts=[s[0]]
        for v in s[1:]:
            if len(v)==2:pts.append(v);continue
            p,q=pts[-1]
            for t in np.linspace(0,1,31)[1:]:
                u=1-t;pts.append((p*u**3+3*v[0]*t*u*u+3*v[2]*u*t*t+v[4]*t**3,q*u**3+3*v[1]*t*u*u+3*v[3]*u*t*t+v[5]*t**3))
        return pts
    def shape(c,*ps):poly(bez(ps),c)
    def ink(c,w,*ps):path(bez(ps),c,w)
    if name=='oval':oval(500,500,498,498,'ffffff')
    elif name in ('ice','copper','wood','al','carbon'):
        # Trois faces avec texture locale et arêtes biseautées.
        if name in ('wood','al'):
            im=Image.new('RGBA',(1000,630));d=ImageDraw.Draw(im)
            ps=[(18,236),(273,44),(970,155),(703,365)]
            ps2=[(18,236),(703,365),(703,580),(18,436)]
            ps3=[(703,365),(970,155),(970,358),(703,580)]
        else:
            ps=[(68,265),(453,40),(936,190),(560,475)]
            ps2=[(68,265),(560,475),(560,948),(68,718)]
            ps3=[(560,475),(936,190),(936,680),(560,948)]
        cl={'wood':('f4ba72','b3703b','74412c'),'al':('deecff','89aabe','536884'),'ice':('e1fcff','75d1ff','3089c9'),'copper':('ffbd77','dd6c38','92482e'),'carbon':('ffffff','cbdae7','8498ad')}[name]
        Y,X=np.mgrid[:im.height,:im.width].astype('f');rng=np.random.default_rng(99)
        for l,(psx,c) in enumerate(zip((ps,ps2,ps3),cl)):
            mask=Image.new('L',im.size);ImageDraw.Draw(mask).polygon(psx,255)
            sh=(.88+.15*np.sin(X*.005-Y*.002+l)+.26*np.exp(-((X+.26*Y-468)/70)**2))
            noise=rng.normal(0,.02,X.shape)
            if name=='wood':
                t=Y-X*.18+20*np.sin(.009*X)*np.cos(.02*Y)+4*np.sin(.056*Y+.02*X)
                noise+=.072*np.sin(t*.13)+.042*np.sin(t*.49)+.039*np.sin((t+X*.02)*1.7)
            if name=='ice':
                t=np.cos(.035*X+.014*Y)+np.sin(.049*Y+.024*X)
                noise+=.055*t+np.exp(-((t-.7)/.095)**2)*.22
            im.paste(Image.fromarray(np.clip((sh+noise)[:,:,None]*rgb(c),0,255).astype('uint8')),(0,0),mask)
            path(psx+[psx[0]],'faffff' if name in ('ice','al','carbon') else 'ffdfa0',7)
        if name=='ice':
            for _ in range(65):
                x,y=rng.integers(150,816),rng.integers(245,776)
                if im.getpixel((int(x),int(y)))[3]:oval(x,y,5,6,'d6faff')
            path([(108,338),(114,683),(344,790)],W,16)
    elif name=='finger':
        shape('cb7152',(300,0),(676,0),(642,696),(622,964,328,975,310,690),(300,0))
        shape('ffb787',(320,0),(649,0),(608,702),(595,924,346,920,331,690))
        rect(365,522,201,277,'ffddbf',86)
        ink('dd875c',10,(350,451),(440,427,523,439,586,458))
        ink('fff0d5',18,(367,45),(370,360))
    else: return extra_asset(name,im,d,poly,oval,rect,path,shape,ink)
    return im

def extra_asset(name,im,d,poly,oval,rect,path,shape,ink):
    raise ValueError(name)

def glass(s,x,y,w,h,p=.68,c=CY,heat=0,bubble=False):
    # y is the base. Hollow lip, meniscus, graduated face and contact shadow.
    l=x-w*.5;r=x+w*.5;v=y-h*p;u=s.u
    s.oval(x,y+15,w*.62,24,'030917',.76)
    s.bar(x,y-h*.5,w,h,'a1dcef',32,.19)
    s.bar(x,y-(y-v)*.5-3,w-18,y-v-7,c,24,.56)
    s.oval(x,y-17,w*.46,15,c,.95)
    s.oval(x,v+9,w*.47,16,c,.95)
    s.oval(x,v+7,w*.38,10,W,.24)
    s.path([(l+4,y-h),(l+4,y-23),(l+19,y-4),(r-19,y-4),(r-4,y-23),(r-4,y-h)],ICE,7,.86)
    s.bar(l+26,y-h*.52,10,h*.77,W,5,.53)
    s.bar(r-29,y-h*.52,22,h*.82,W,7,.18)
    for n in range(8):
        yy=y-41-n*(h-76)/7;s.path([(r-11,yy),(r-39-20*(n%2),yy)],W,4,.8)
    s.oval(x,y-h,w*.53,14,ICE,.95);s.oval(x,y-h+1,w*.49,9,'24475a')
    if heat:
        s.halo(x,y-15,w*.63,OR,heat*.68)
        s.bar(x,y-40,w*.62,17,'f85333',9);s.bar(x,y-43,w*.61,6,SUN,3)
    if bubble:
        for i in range(24):
            f=(u*(.44+.07*(i%5))+.31*i)%1
            s.dot(x+w*.29*sin(i*6.92+f*.43),y-51-f*(y-v-61),4+f*10,W,.68,3)
def thermo(s,x,y,h,p,txt='',c=RED):
    p=ramp(p)
    s.bar(x,y-h/2,44,h,ICE,22);s.bar(x,y-h/2,22,h-24,'446488',11)
    s.dot(x,y,39,ICE);s.dot(x,y,31,c)
    s.bar(x,y-(h-26)*p/2,20,max(15,(h-26)*p),c,10)
    for i in range(11):
        s.bar(x+39,y-38-i*(h-61)/10,28 if i%5==0 else 14,3,ICE)
    if txt:s.label(txt,x,y-h-56,42,c,234)
def lcd(s,x,y,txt,w=320,c=MINT):
    s.bar(x,y+7,w,98,'122332',23)
    s.bar(x,y,w,96,'8eafbe',23)
    s.bar(x,y,w-12,84,'071423',19)
    s.label(txt,x,y,48,c,w-34)
def chart(s,series,xnames,ynames,xlab='',ylab=''):
    x,y,w,h=232,942,625,421
    s.bar(540,766,852,598,'071728',38,.65)
    for yy,v in ynames:
        Y=y-yy*h;s.path([(x,Y),(x+w,Y)],DIM,2,.32);s.label(v,x-60,Y,32,ICE,98)
    for xx,v in xnames:
        X=x+w*xx;s.path([(X,y),(X,y-h)],DIM,2,.23);s.label(v,X,y+41,32,ICE,129)
    s.arrow(x,y,x+w+37,y,ICE,4);s.arrow(x,y,x,y-h-23,ICE,4)
    if ylab:s.label(ylab,270,445,35,CY,288)
    if xlab:s.label(xlab,880,1024,32,DIM,160)
    for points,c,p in series:
        for i,((a,b),(g,j)) in enumerate(zip(points,points[1:])):
            f=ramp(p*(len(points)-1)-i)
            if not f: break
            X=x+w*(a+(g-a)*f);Y=y-h*(b+(j-b)*f)
            s.path([(x+w*a,y-b*h),(X,Y)],c,8)
            if f<1 or i==len(points)-2:s.dot(X,Y,12,c)
def bars(s,data,q):
    n=len(data);h=min(204,562/n);f=.015+.985*E(q*1.9)
    for i,(t,v,c,r) in enumerate(data):
        y=754+(i-(n-1)/2)*h
        s.label(t,329,y-51,40,ICE,363);s.label(v,768,y-51,44,c,339)
        s.bar(540,y+21,754,39,'294052',16)
        w=max(6,r*f*754);s.bar(163+w/2,y+21,w,39,c,min(w/2,16))
        s.dot(163+w,y+21,12,W,.79)


def measure(s,t,q):
    p=E(1.22*q);u=s.u
    if t in ('copper','water20','mix','balance','cuterm','wterm','eqmix','mixpoint'):
        hot=t=='copper';cold=t=='water20'
        if hot or cold:
            if hot:
                s.halo(462,730,422,OR,.65);s.item('copper',429,774,460,.04*sin(u))
            else:glass(s,438,974,400,450)
            thermo(s,801,921,385,.96 if hot else .26,'100 °C' if hot else '20 °C',OR if hot else CY)
            s.foot('1 kg đồng' if hot else '1 kg nước')
        else:
            y=520+322*p if t=='mix' else 846
            glass(s,540,999,461,429,.61+.11*(p if t=='mix' else 1))
            s.halo(537,y,218,OR,.7-.42*p);s.item('copper',538,y,220,.15*(1-p))
            if t not in ['mix','mixpoint']:
                for d in [-1,1]:s.flow(540+d*94,y,540+d*187,y-90,OR,3)
            v=ramp((p-.53)*2.15) if t=='mix' else (1 if t in ['mixpoint','eqmix'] else p)
            thermo(s,209,949,372,.96-.68*v,'Đồng',OR);thermo(s,867,949,372,.21+.07*v,'Nước',CY)
            if t=='cuterm':s.math(r'380\,(100-t)')
            elif t=='wterm':s.math(r'4200\,(t-20)')
            elif t=='eqmix':s.math(r'380(100-t)=4200(t-20)',51)
            elif t in ['mix','mixpoint']:s.foot('Nhiệt độ chung ≈ 26,6 °C')
            else:s.math(r'Q_{\mathrm{Cu}}+Q_{\mathrm{H_2O}}=0')
    elif t in ('middle','middleok','equalcap'):
        X=540 if t!='middleok' else 540-282*p
        for x,c,n in [(207,CY,'20 °C'),(874,OR,'100 °C')]:
            s.halo(x,749,201,c);s.label(n,x,862,42,c)
        s.bar(540,748,687,19,DIM)
        for i in range(9):s.bar(207+i*83.33,751,7,59 if i%4==0 else 30,W)
        s.arrow(X,588,X,695,MINT)
        s.num('60 °C ?' if t=='middle' else '60 °C' if t=='equalcap' else '26,6 °C',X,516,MINT,55)
        s.foot('Chỉ lấy trung bình khi nhiệt dung bằng nhau' if t!='middle' else 'Lấy trung bình cộng?')
    elif t in ['cucap','wcap','capacity','perdegree','bad60']:
        if t=='bad60':
            bars(s,[('Đồng tỏa','15 200 J',OR,15.2/168),('Nước cần','168 000 J',CY,1)],q)
            s.foot('Thiếu tới 152 800 J',SUN)
        elif t=='perdegree':
            bars(s,[('Đồng nguội','≈ 11 °C',OR,1),('Nước ấm lên','1 °C',CY,.091)],q);s.foot('Cùng lượng nhiệt trao đổi')
        else:
            bars(s,[('Đồng','380 J',OR,380/4200),('Nước','4 200 J',CY,1)],q)
            if t=='capacity':s.math(r'C=m\,c')
            else:s.foot('1 kg   •   Tăng 1 K')
    elif t=='sea':
        s.halo(710,573,262,OR,.7);s.dot(710,573,103,SUN)
        s.bar(538,881,791,296,'287095',44)
        for j in range(6):
            s.path([(155+i*19,745+j*46+9*sin(u*1.4+i*.43+j)) for i in range(41)],CY if j%2==0 else SKY,9,.77)
        for j in range(11):
            s.bar(695+23*cos(u+j),753+j*20,157-12*j,7,SUN,3,.85)
        s.foot('Cần nhiều năng lượng để biển ấm lên')
    elif t in ['linear']:
        chart(s,[([(0,0),(.35,.35),(1,1)],MINT,p)],[(0,'2'),(.35,'9'),(1,'22')],[(0,'0'),(.35,'35'),(1,'100')],'h (cm)','t (°C)')
        s.foot('Giả sử chất lỏng nở đều')
    elif t in ['blank','ruler','bulb','ticks','divide','interpol','answer35']:
        h=.1+.8*(.35 if t in ['answer35','interpol','blank','ruler'] else .35+.65*p)
        if t=='blank':h+=.092*sin(u*1.7)
        x=365
        s.bar(x,706,66,551,ICE,32);s.bar(x,706,41,530,'345374',18)
        s.dot(x,977,66,ICE);s.dot(x,977,56,RED)
        s.bar(x,977-h*250,36,h*500,RED,15)
        if t not in ['blank','bulb']:
            n=round(p*100) if t=='divide' else 100
            for j in range(n+1):s.bar(475,927-j*4,119 if j%10==0 else 43,3 if j%10==0 else 1.8,ICE,1)
            for y,txt,c in [(527,'22 cm',SUN),(927,'2 cm',CY)]+([(787,'9 cm',MINT)] if t in ['answer35','interpol','ruler'] else []):
                s.path([(402,y),(589,y)],c,5);s.label(txt,716,y,47,c)
        else:
            s.label('Không vạch' if t=='blank' else 'Chất lỏng nở',706,700,44,SUN,360)
            s.arrow(x+129,881,x+129,566,OR)
        if t=='interpol':s.math('9-2=7\\ \\mathrm{cm}')
        elif t=='answer35':s.math(r'\frac{7}{20}\times100=35')
        else:s.foot({'ticks':'22 cm − 2 cm = 20 cm','divide':'Mỗi 2 mm ứng với 1 °C','blank':'Mực chất lỏng chỉ là một độ cao','bulb':'Mô hình ống có tiết diện đều','ruler':'Thước chưa cho biết nhiệt độ'}[t])
    elif t in ['zeroice','zeroh','steamref','hundred','unknown']:
        cold=t in ['zeroice','zeroh'];hot=t in ['steamref','hundred']
        glass(s,482,985,455,325,.58,CY,1 if hot else 0,hot)
        if cold:
            for j in range(5):s.item('ice',326+75*j,823+12*cos(u+j),96,.25*j)
        if hot:
            for j in range(10):
                f=(.4*u+j*.71)%1;s.halo(458+139*sin(j)+32*cos(u+j),774-345*f,103,W,.32*(1-f))
        thermo(s,478,719 if hot else 890,295 if hot else 394,.97 if hot else .14 if cold else .43)
        lcd(s,781,557,'22 cm' if hot else '2 cm' if cold else '9 cm',234)
        s.foot('0 °C   •   Nước và băng' if cold else '100 °C   •   Hơi nước ở 1 atm' if hot else 'Đã chờ số chỉ ổn định')
    elif t in ['kelvin','absolute','offset','delta']:
        low=t in ['kelvin','absolute']
        for i,x in enumerate([325,743]):
            thermo(s,x,919,347,.12 if low else .34+.45*p,'K' if i else '°C',CY if i else OR)
            s.label((['−273,15','0'] if low else ['35 → 40','308,15 → 313,15'])[i],x,1011,43,W,380)
        s.foot('T (K) = t (°C) + 273,15' if low else 'Δt = 5 °C     •     ΔT = 5 K')
    elif t in ['ac','bc','abc','net']:
        pts=[(291,863),(788,863),(540,552)]
        for i,j in [(0,2),(1,2),(0,1)]:
            if t in ['ac','bc'] and (i!=(0 if t=='ac' else 1) or j!=2):continue
            x,y=pts[i];X,Y=pts[j]
            s.path([(x,y),(x+(X-x)*p,y+(Y-y)*p)],SUN,9)
        for j,(x,y) in enumerate(pts):
            c=[CY,OR,MINT][j];s.halo(x,y,194,c)
            s.dot(x,y,106,NAV);s.dot(x,y,106,c,1,6);s.num('ABC'[j],x,y,c)
        s.foot({'ac':'A và C cùng nhiệt độ','bc':'B và C cùng nhiệt độ','abc':'A và B cũng cân bằng nhiệt','net':'Trao đổi nhiệt ròng bằng 0'}[t])
    elif t in ['dropbig','droplow','capacitysmall','probes']:
        small=t in ['capacitysmall','probes'];x=534
        s.bar(x,949,697,49,DIM);s.oval(x,866,130,67,CY);s.oval(x-69,851,31,15,W,.68)
        w=38 if small else 186;Y=630+230*(p if t=='dropbig' else 1)
        s.bar(x,Y-166,w,350,'7799b5',w*.27);s.bar(x-w*.23,Y-174,w*.13,297,W,6,.73)
        for j in [-1,1]:s.flow(x+j*110,831,x+j*w*.28,728,SUN,3)
        s.foot('Đầu dò nhỏ so với mẫu' if small else 'Giọt nước truyền nhiệt cho đầu dò')
    else:
        for j,x in enumerate([322,752]):
            glass(s,x,963,328,379,.65);s.label('AB'[j],x,1024,43,ICE)
            if t=='twocup' or (t!='both30' and j!=(1 if t=='probeB' else 0)):continue
            f=1 if t=='both30' else 1-exp(-5*q)
            Y=868 if t!='probeheat' else 835+41*p
            s.bar(x,Y-177,25,354,ICE);s.dot(x,Y,21,SUN)
            lcd(s,x,Y-372,str(round(20+10*f))+' °C',246)
        s.foot('Không tiếp xúc trực tiếp' if t=='twocup' else 'Đo trong lòng chất lỏng')

DRAW={'blank':measure, 'ruler':measure, 'bulb':measure, 'linear':measure, 'zeroice':measure, 'zeroh':measure, 'steamref':measure, 'hundred':measure, 'ticks':measure, 'divide':measure, 'unknown':measure, 'interpol':measure, 'answer35':measure, 'kelvin':measure, 'absolute':measure, 'delta':measure, 'offset':measure}
