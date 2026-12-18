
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


@lru_cache(None)
def leslie(thermal):
    im=Image.new('RGBA',(980,970));d=ImageDraw.Draw(im)
    faces=[[(40,215),(475,34),(945,206),(500,375)],[(40,215),(500,375),(500,925),(40,764)],[(500,375),(945,206),(945,745),(500,925)]]
    y,x=np.mgrid[:970,:980].astype('f');rng=np.random.default_rng(14)
    for i,f in enumerate(faces):
        m=Image.new('L',im.size);ImageDraw.Draw(m).polygon(f,255)
        if i==0:
            v=.73+.19*np.sin((x+y)*.011)
            rgbv=(255,109,66) if thermal else (197,213,222)
        elif i==1:
            v=.73+.16*np.cos(y*.012)+.17*np.sin(x*.007)+rng.normal(0,.048,x.shape)
            rgbv=(34,44,62) if not thermal else (255,103,20)
        else:
            v=.66+.28*np.sin(.021*(x-y*.27))+.11*np.cos(.056*(x-y*.26))
            rgbv=(184,219,243) if not thermal else (70,104,255)
        z=rgbv*v[...,None]
        if thermal and i==1:
            z[:,:,0]=251;z[:,:,1]=233*np.exp(-((x-259)**2+(y-556)**2)/138000);z[:,:,2]=41
        im.paste(Image.fromarray(np.clip(z,0,255).astype('uint8')),(0,0),m)
        d.line(f+[f[0]],'#cdeafd',9,joint='curve')
    d.ellipse((362,131,597,263),'#172635','#eeeeff',9);d.ellipse((389,168,565,235),'#5daacb')
    return im
def radiation(s,t,q):
    p=E(q);u=s.u
    if t=='turnfaces':
        spin=-.51+.51*E((u-10.97)/1.34)+sum(E((u-start)/.68) for start in (13.84,15.21,16.31))
        faces=[('Đen nhám','131c2b'),('Sơn trắng','f3f4ef'),('Kim loại mờ','97a3ad'),('Đánh bóng','bbd3e9')]
        s.oval(540,972,341,48,'081421')
        s.label('Đo tiếp xúc   •   90 °C',540,460,42,SUN)
        for i,(label,c) in enumerate(faces):
            angle=(i-spin)*pi/2
            w=426*cos(angle)
            if w<1:continue
            x=540+213*sin(angle)
            s.bar(x,742,w+1,423,c,1)
            s.bar(x,742,w,423,'081627',1,.45*(1-cos(angle)))
            if i==3:
                for j in range(13):
                    dx=(j-6)*w/13
                    intensity=.48*(1+sin(j*1.37+angle*6+.9*sin(u)))
                    s.bar(x+dx,742,w/13,410,'f1ffff',1,intensity)
            for y in [535,949]:s.bar(x,y,w,10,ICE,1)
            for d in [-1,1]:s.bar(x+d*w/2,742,7,422,DIM,1)
        s.label(faces[round(spin)%4][0],540,1024,45,ICE)
        s.foot('Nhiệt độ đo được gần như nhau')
    elif t=='sides':
        for j,(txt,c) in enumerate([('Đen nhám','111a27'),('Trắng','eff4f7'),('Mờ','89a1ac'),('Bóng','c6e6fa')]):
            x=221+j*213
            s.bar(x,727,189,359,c,11)
            if j==3:
                for k in range(6):s.bar(x,598+46*k,171,23,W,11,.58+.33*sin(k+u),.15)
            s.label(txt,x,974,32,ICE,188)
            s.label('90 °C',x,484,34,SUN)
        s.foot('Nhiệt độ khi đo tiếp xúc')
    elif t in ['cube','thermal','compareIR','tape','shift']:
        ir=t!='cube'
        s.halo(540,795,442,OR if not ir else VIO,.42)
        s.oval(540,967,351,46,NAV)
        s.pic(leslie(ir),540,745,602)
        if t=='shift':
            s.bar(633+99*p,775-39*p,116,204,'ff9237',13,.75)
            s.label('Vật ấm phản xạ',783,492,32,ICE,305)
        elif t=='tape':
            s.bar(657,794,71,213,SUN,3);s.arrow(927,610,702,756,SUN)
            s.label('Vùng chuẩn',817,544,35,ICE,259)
        elif t in ('compareIR','thermal'):
            s.label('Đen nhám',258,502,37,SUN,230)
            s.label('Kim loại bóng',822,502,37,SKY,277)
        else:
            for j in range(5):
                f=(u*.81+j*.2)%1
                s.halo(537+39*sin(j+f*4),555-f*139,77,W,.47*(1-f))
        s.foot('Ảnh nhiệt mô phỏng' if ir else 'Nước nóng trong hộp kim loại')
    elif t in ['black','eps','mirror']:
        mirror=t=='mirror'
        s.bar(271,761,179,494,'0d1523' if not mirror else '8bafcb',12)
        s.bar(358,761,12,494,W)
        if mirror:
            for j in range(7):s.bar(261,586+58*j,128,23,W,9,.55,.21)
        for j in range(1 if mirror else 6):
            y=578+71*(2 if mirror else j)
            s.path([(371+12*k,y+14*sin(k*.59-5*u+j)) for k in range(42)],OR,5)
            s.arrow(850,y,905,y,SUN,6)
        s.label('Phần tự phát',697,493,40,SUN)
        if t=='eps':s.math(r'0\leq\varepsilon\leq1')
        else:s.foot('Ví dụ   ε ≈ 0,05 – 0,10' if mirror else 'Ví dụ   ε ≈ 0,95')
    elif t in ['flask','flaskcut']:
        s.bar(514,766,426,558,DIM,94)
        s.bar(514,766,398,544,'132644',86)
        s.bar(514,761,299,450,W,72)
        s.bar(514,763,270,412,'1b3650',61)
        s.bar(514,802,252,325,OR,62)
        s.bar(514,536,260,129,'45637c',28)
        s.bar(514,474,313,94,ICE,29)
        s.halo(514,814,255,SUN,.65)
        for i in range(3):
            s.arrow(458,735+i*79,388,700+i*79,SUN,5);s.arrow(388,700+i*79,465,665+i*79,ICE,5)
        s.label('Chân không',843,560,31,ICE,228)
        s.arrow(831,613,689,704,ICE)
        s.foot('Lớp phản xạ hạn chế trao đổi bức xạ')
    else:
        reflect=t in ['reflect','mirrorcam']
        s.bar(198,763,108,470,'89bedd' if reflect else '101e2d',20)
        s.bar(247,763,12,426,W)
        if reflect:
            s.bar(731,530,337,91,'536678',12)
            s.label('Tường 25 °C',731,530,35,W)
            s.flow(697,583,269,728,CY,8)
        else:
            s.halo(233,758,223,RED,.55);s.label('Vật ấm',226,455,38)
        s.flow(269,728,693,892,CY if reflect else OR,8)
        s.bar(813,897,199,158,'365576',30)
        s.bar(706,897,59,114,ICE,13);s.dot(813,897,43,NAV);s.dot(813,897,25,SKY)
        s.label('Camera',825,1016,34,W)
        s.foot('Bức xạ môi trường phản xạ' if reflect else 'Bức xạ từ bề mặt đi vào máy dò')

DRAW={'turnfaces':radiation,'shift':radiation,'cube':radiation, 'sides':radiation, 'thermal':radiation, 'compareIR':radiation, 'radiate':radiation, 'sensor':radiation, 'eps':radiation, 'black':radiation, 'mirror':radiation, 'reflect':radiation, 'mirrorcam':radiation, 'flask':radiation, 'flaskcut':radiation, 'tape':radiation}
