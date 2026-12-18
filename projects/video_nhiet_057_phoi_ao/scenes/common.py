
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


def molecules(s,t,q):
    u=s.u;p=E((q-.08)/.77)
    liquid=t in ('return','escape','evap','fast','saltions','balanceice','iceedge')
    s.halo(540,772,492,'1378ad',.69)
    if liquid:
        s.bar(540,860,742,351,'14699b',44,.63)
        s.bar(540,692,710,6,CY,3)
    pts=[]
    for j in range(6):
        for i in range(8):
            a=i+j*8
            x=244+i*81+41*(j%2);y=530+j*87
            m=p if t in ('icegrid','sublimate') else .07
            if liquid:y=733+j*52;m=.8
            if t in ('balanceice','iceedge','saltions') and j>2:m=.04 if t!='saltions' else p
            X=x+sin(u*2.3+a*7)*(3+29*m);Y=y+cos(3*u+a*3.4)*(3+23*m)
            if liquid and t not in ('balanceice','iceedge','saltions') and j<2 and a%3==0:
                f=(u*(.46 if t=='fast' else .25)+a*.31)%1
                Y=735-259*(1-f if t=='return' and i%2==0 else f)
            if t=='sublimate':Y-=p*(85+45*sin(a));X+=p*93*cos(a)
            pts.append((X,Y))
            if j and (not liquid or t in ('balanceice','iceedge','saltions') and j>=4):
                s.path([pts[a-8],(X,Y)],SKY,4,.68*(1-m))
            if i and not liquid:s.path([pts[a-1],(X,Y)],SKY,4,.55*(1-m))
    for a,(x,y) in enumerate(pts):
        if t=='saltions' and a%5==0:
            s.dot(x,y,23,SUN if a%2 else MINT);s.label('+' if a%2 else '−',x,y,27,NAV,48)
        else:
            c=CY if a%9 else MINT
            s.dot(x,y,19,c);s.dot(x-5,y-6,7,W,.58)
            if t=='sublimate':
                for d in [-1,1]:s.dot(x+d*20,y,10,RED)
            else:
                for d in [-.93,.93]:
                    b=d+u*.46+a*2
                    s.dot(x+20*cos(b),y+20*sin(b),9,ICE)
    s.foot({'crystal':'Băng rắn','sublimate':'CO₂ rắn   →   CO₂ khí','icegrid':'Băng   →   Nước lỏng','saltions':'Ion Na⁺ và Cl⁻','balanceice':'Số phân tử đi ≈ số trở về','iceedge':'Nước và băng','return':'Thoát ra và quay lại','evap':'Hóa hơi ở mặt thoáng','fast':'Nhiều phân tử thoát ra hơn','escape':'Nhận đủ năng lượng'}[t])

def plateau(s,t,q):
    s.path([(220,461),(220,971),(895,971)],DIM,5)
    s.label('T (°C)',225,424,30,ICE);s.label('t (s)',890,1011,30,ICE)
    s.label('0',175,745,43,SUN)
    pts=[(240,905),(363,745),(740,745),(874,511)]
    for i,(x,y) in enumerate(pts[:-1]):
        a=ramp(q*3.4-i)
        X,Y=pts[i+1];xx=x+(X-x)*a;yy=y+(Y-y)*a
        if a>0:
            s.path([(x,y),(xx,yy)],(CY,SUN,RED)[i],11)
            if a<1 or i==2:s.dot(xx,yy,13,W)
    s.label('Băng và nước',550,670,41,SUN,360,E((q-.25)*5))
    s.foot('Nóng chảy ở áp suất thường')


def lab(s,t,q):
    u=s.u;p=E(q*1.32)
    if t in ('slope1','slope2','mass1','mass2'):
        if t.startswith('slope'):
            a=t=='slope2'
            chart(s,[([(0,0),(.50,1)],SUN,1 if a else p), ([(0,0),(.9667,1)],CY,p if a else 0)],[(0,'0'),(.5,'90'),(.9667,'174')],[(0,'25'),(.5,'27'),(1,'29')],'t (s)','T (°C)')
            s.foot('200 g  /  90 s' if not a else '400 g  /  174 s',CY if a else SUN)
        else:
            a=t=='mass2'
            chart(s,[([(0,1),(1,.6)],CY,1 if a else p), ([(0,1),(1,0)],SUN,p if a else 0)],[(0,'0'),(.5,'30'),(1,'60')],[(0,'90'),(.6,'96'),(1,'100')],'t (s)','m (g)')
            s.foot('Bình mẫu 100 g, giảm '+('10 g' if a else '4 g'))
    elif t in ('weigh','weigh2','heater','leak','cupheat','boilloss','boil','hotboil','rate','rate1','rate2','evscale','condense','lid'):
        boiling=t in ('boil','hotboil','boilloss','rate','rate1','rate2','evscale','condense','lid')
        sc=t in ('weigh','weigh2','rate','rate1','rate2','evscale')
        v= t in ('weigh2','rate2','hotboil')
        glass(s,489,890,448,340,.58+.24*p if t=='weigh2' else .72-.14*p if boiling else .49,CY,.85 if not sc or boiling else 0,boiling and t!='condense')
        if boiling:
            for i in range(19):
                a=(u*(.34+.12*v)+i*.316)%1
                s.halo(491+145*sin(i*.74+1.1*a),586-a*178,54+60*a,ICE,(.7 if v else .43)*sin(a*pi))
        if t=='lid':s.bar(495,498-74*p,516,28,DIM,12,rot=p*-.2)
        if sc:
            s.bar(489,956,510,132,'527182',23)
            count=(100-(10 if v else 4)*p) if boiling else (400 if v else 200)
            lcd(s,489,960,('%.1f g'%count).replace('.',','),310)
        else:
            s.bar(489,920,535,57,'7995a8',22);s.bar(489,909,475,11,OR,5)
            s.halo(489,930,195,RED,.26)
        thermo(s,810,875,307,1 if boiling else .38+.18*p,'100 °C' if boiling else f'{25+int(4*p)} °C',SUN)
        if t in ('leak','boilloss','cupheat'):
            s.flow(303,684,147,551,OR)
            s.flow(683,663,800,450,OR)
        if t=='condense':
            s.bar(493,462,420,21,DIM,7)
            for i in range(6):s.oval(330+i*60,489+57*((i*.62+u)%1),10,16,CY)
        s.foot({'heater':'Dây đốt   /   40 W','cupheat':'Cốc và dụng cụ cũng nóng lên','leak':'Nhiệt tỏa ra môi trường','weigh':'Lượt 1   /   200 g','weigh2':'Lượt 2   /   400 g','boilloss':'Một phần công suất bị mất','boil':'Áp suất 1 atm','hotboil':'Nhiều bọt hơi hơn','rate':'Đo lượng nước mất đi','rate1':'200 W   /   60 s','rate2':'426 W   /   60 s','evscale':'Đang sôi','condense':'Hơi → nước lỏng + nhiệt','lid':'Tránh luồng hơi nóng'}[t])
    elif t in ('funnel','drip','twinice','office','onice','scaleice'):
        both=t in ('twinice','office','onice')
        for j in ([0,1] if both else [1]):
            x=323+430*j if both else 515
            s.label('20 W' if j else '0 W',x,468,46,OR if j else CY)
            s.path([(x-154,555),(x-20,694),(x-20,745),(x+20,745),(x+20,694),(x+154,555),(x-154,555)],ICE,8)
            for i in range(8):
                s.item('ice',x+((i%4)-1.5)*(49 if i<4 else 31),562+47*(i//4)+12*p,76-12*p,j+i*.37)
            s.bar(x,643,134,12,OR if j else DIM,6)
            if j:s.halo(x,632,112,OR,.58)
            glass(s,x,932,195,143,.25+p*(.43 if j else .13))
            s.oval(x,749+104*((u*(2 if j else .64))%1)**2,9,15,CY)
            lcd(s,x,993,('%.1f g'%((24 if j else 6)*p)).replace('.',','),270)
        if not both:thermo(s,801,774,224,.19,'0 °C',CY)
        s.foot('Minh họa   /   300 s' if both else 'Nước tan được hứng trên cân')
    else:
        d={
        'cwater':([('Nước','1 kg',CY,1),('Tăng','1 K',SUN,.53)],r'Q=mc\Delta T'),
        'highc':([('Nước','840 J/K',CY,.84),('Dụng cụ','60 J/K',OR,.06)],r'C_{\rm total}=mc+C_k'),
        'eq1':([('Lượt 1','200 g',CY,.5),('Thời gian','90 s',SUN,.52)],r'P\Delta t_1=(m_1 c+C_k)\Delta T'),
        'eq2':([('Lượt 2','400 g',CY,1),('Thời gian','174 s',SUN,1)],r'P\Delta t_2=(m_2 c+C_k)\Delta T'),
        'cancelc':([('Lượt 1','3 600 J',SUN,.52),('Lượt 2','6 960 J',CY,1)],r'\Delta Q = (m_2-m_1)c\Delta T'),
        'diffc':([('Thời gian','174 − 90 s',SUN,.49),('Năng lượng','3 360 J',CY,.78)],r'40\times 84=3360\ \mathrm{J}'),
        'resc':([('Khối lượng','0,2 kg',CY,.5),('Độ tăng','4 K',SUN,.81)],r'c=\frac{P(\Delta t_2-\Delta t_1)}{(m_2-m_1)\Delta T}'),
        'lambda':([('Nhiệt lượng','334 kJ',OR,1),('Nước đá','1 kg',CY,1)],r'Q=\lambda m'),
        'kiloice':([('Đá','0,5 kg',CY,.5),('Nhiệt lượng','167 kJ',SUN,.5)],r'\lambda\approx 3{,}34\times10^5\ \mathrm{J/kg}'),
        'subice':([('Bật','24 g',SUN,1),('Tắt','6 g',CY,.25),('Chênh lệch','18 g',MINT,.75)],r'\Delta m=m_1-m_0=0{,}018\ \mathrm{kg}'),
        'lcalc':([('Công suất','20 W',OR,.48),('Thời gian','300 s',MINT,1)],r'\lambda=\frac{Pt}{m_1-m_0}'),
        'lvalue':([('Cấp điện','6 000 J',OR,1),('Băng tan thêm','18 g',CY,.78)],r'\frac{6000}{0{,}018}\approx333\,333\ \mathrm{J/kg}'),
        'equivalent':([('Tan 1 kg đá','334 kJ',SKY,1),('Nước 1 kg','≈ 79,5 K',SUN,.994)],r'\Delta T=\frac{334000}{4200}'),
        'latent':([('Nước sôi','1 kg',CY,1),('Cần cung cấp','2,26 MJ',OR,1)],r'L=\frac Qm'),
        'kiloheat':([('Nước sôi','0,5 kg',CY,.5),('Cần cung cấp','1,13 MJ',OR,.5)],r'Q=Lm'),
        'ratediff':([('Lượt 1','200 W',CY,.47),('Lượt 2','426 W',OR,1)],r'\Delta P=226\ \mathrm{W}'),
        'lsteam':([('Mất thêm','6 g/phút',CY,1),('Mỗi giây','0,1 g',SUN,.62)],r'L=\frac{P_2-P_1}{r_2-r_1}'),
        'steamval':([('1 g','2 260 J',CY,.36),('1 kg','2,26 MJ',OR,1)],r'L=2{,}26\times10^6\ \mathrm{J/kg}'),
        'threebars':([('Nóng chảy','334 kJ',CY,.148),('Từ 0 lên 100 °C','420 kJ',SUN,.186),('Hóa hơi','2 260 kJ',OR,1)],r'm=1\ \mathrm{kg}')}
        rows,tex=d[t];bars(s,rows,q);s.math(tex.replace(r'\frac Qm',r'\frac{Q}{m}').replace(r'\rm total',r'\mathrm{t}'))


def blouse(s,x,y,width,rot=0):
    s.pic(shirt_art(),x,y,width,rot)
@lru_cache(None)
def shirt_art():
    im=Image.new("RGBA",(900,830));d=ImageDraw.Draw(im)
    outline=[(316,30),(449,93),(574,30),(733,90),(883,314),(712,431),(660,361),(669,798),(228,798),(235,361),(182,431),(14,314),(161,90)]
    mask=Image.new('L',im.size);ImageDraw.Draw(mask).polygon(outline,255)
    y,x=np.mgrid[:830,:900].astype('f')
    l=.86+.07*np.cos(.035*x+.002*y)+.04*np.sin(.06*x+.009*y)+.1*np.cos(.007*y+.008*x)+.07*np.cos(x*2.2)*np.cos(y*2.3)
    l*=1-.3*np.exp(-(((x-423)/180)**2+((y-601)/183)**2))
    im.paste(Image.fromarray(np.clip(l[...,None]*(89,219,251),0,255).astype('uint8')),(0,0),mask)
    d.line(outline+[outline[0]],'#bdeefb',7,joint='curve')
    d.line([(309,38),(445,134),(588,38)],'#1c6076',29)
    d.line([(65,258),(210,364)],'#cff6ff',16)
    d.line([(843,258),(686,364)],'#cff6ff',16)
    d.line([(238,757),(660,757)],'#cff6ff',15)
    d.polygon([(470,265),(605,265),(605,398),(540,431),(470,398)],'#2596bb')
    d.line([(468,273),(607,273)],'#c8feff',12)
    return im
def drying(s,t,q):
    u=s.u;p=E(q)
    if t=='thread':
        s.halo(541,730,456,CY,.3)
        for k in range(9):
            x=208+k*81
            s.bar(x,756,52,504,'65c4dc',24)
            for i in range(6):
                y=571+i*76
                if k==0:s.bar(535,y,726,43,'2a86b0',19)
                if (k+i)%2==0:s.bar(x,y,59,62,CY,12)
                if (k+3*i)%7==0:
                    s.dot(x+28,y-14,26,SKY);s.dot(x+20,y-21,8,W)
        s.foot('Nước bám giữa các sợi vải')
    elif t=='liquid':
        s.bar(540,759,718,464,'144b78',48)
        for a in range(38):
            z=u*(1.3+.28*(a%8))
            x=211+a%7*105+29*sin(z+3*a);y=586+a//7*67+24*cos(z*.83+a)
            s.dot(x,y,19,SUN if a%8==7 else CY);s.dot(x-6,y-7,6,W)
        s.foot('Phân tử chuyển động nhanh và chậm')
    elif t in ['skinwet','coolskin']:
        s.item('finger',540,781,506)
        for j in range(16):
            f=(u*.38+j*.28)%1;a=j%2*2-1
            x=530+a*(63+f*288);y=666+(j*71)%306-209*f
            s.dot(x,y,16,CY,1-f);s.dot(x-4,y-4,5,ICE,1-f)
        for x in [324,719]:s.flow(x,910,x,540,OR,5)
        s.foot('Bay hơi lấy nhiệt từ da')
    else:
        close=t=='closet';humid=t in ['humid','closet'];wind=t=='wind'
        if close:
            s.bar(540,727,676,614,'aecfd7',31,.18)
            s.path([(206,432),(206,1025),(874,1025),(874,432),(206,432)],SKY,6)
        if t=='sunshirt':
            s.halo(817,536,235,SUN,.86);s.dot(817,536,68,SUN)
            for i in range(12):
                a=i*pi/6+u*.25;s.path([(817+85*cos(a),536+85*sin(a)),(817+104*cos(a),536+104*sin(a))],SUN,6)
        s.path([(146,486),(540,514),(922,486)],ICE,6)
        if t=='fold':
            s.bar(540,726,280,449,'207ba6',20)
            s.bar(540,680,268,350,CY,19)
            for x in [438,464,611,652]:s.bar(x,684,9,323,SKY,5)
        else:
            blouse(s,522 if not wind else 562+16*sin(u*3),751,538,.048*sin(u*(3 if wind else 1.32)))
        for x in [446,608]:s.bar(x,513,20,73,SUN,7,rot=.13)
        for j in range(51 if humid else 15):
            f=(u*(.45 if wind else .29)+j*.61)%1
            x=(221 if wind else 313)+(j*76)%392+f*(327 if wind else 35)*(.81+.22*sin(j))
            y=975-(j*87)%298-f*(181 if wind else 233)
            s.dot(x,y,4+j%5,W if not humid else CY,.86*sin(pi*f))
        if wind:
            for j in range(3):s.flow(164,607+j*157,856,576+j*157,ICE,6,1.8)
        s.foot({'shirt':'Nước lỏng → hơi nước','wind':'Gió cuốn lớp khí ẩm đi','fold':'Ít bề mặt tiếp xúc','spread':'Trải rộng áo','humid':'Khí ẩm làm áo khô chậm','closet':'Hơi nước tích tụ','sunshirt':'Nóng hơn, bay hơi nhanh hơn'}[t])

DRAW={'shirt':drying, 'sunshirt':drying, 'thread':drying, 'liquid':drying, 'escape':molecules, 'return':molecules, 'evap':molecules, 'boil':lab, 'fast':molecules, 'fold':drying, 'spread':drying, 'wind':drying, 'humid':drying, 'closet':drying, 'skinwet':drying, 'coolskin':drying}
