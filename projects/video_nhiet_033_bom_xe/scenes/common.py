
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


def piston(s,x,h,w,c,speed=1,lock=False,heat=False):
    y=969;v=y-h;u=s.u;r=w/2
    s.halo(x,820,320,c,.2)
    s.bar(x,764,w,456,'6ca3ba',16,.17)
    s.bar(x,v+h/2,w-30,h,c,8,.14)
    for a in range(32):
        j=a+1
        X=x+.79*r*(1-2*abs((j*.71+u*(.35+j%6*.04)*speed)%2-1))
        Y=y-25-(h-50)*abs((j*.34+u*(.6+j%7*.09)*speed)%2-1)
        s.dot(X,Y,9,c);s.dot(X-2,Y-3,3,W)
    for i in [-1,1]:
        s.bar(x+i*r,753,19,450,DIM,7)
        s.bar(x+i*r-4,751,6,438,W,3)
    s.bar(x,978,w+37,23,ICE,6)
    s.bar(x,(v+455)/2,32,v-455,DIM,4);s.bar(x-6,(v+455)/2,9,v-455,W)
    s.bar(x,452,w*.65,36,'ffb960')
    s.bar(x,v,w-14,47,ICE,8);s.bar(x,v-1,w-15,22,'547b92',6)
    if lock:
        for j in [-1,1]:
            s.bar(x+j*(r-8),v,67,24,RED,5)
            s.dot(x+j*r,v,7,NAV)
    if heat:
        s.halo(x,981,145,OR,.75)
        s.bar(x,1008,w*.82,16,RED)
        for i in range(-2,3):s.arrow(x+i*w/7,1027,x+i*w/7,962,OR,4)
def gas(s,t,q):
    p=E(q*1.32);u=s.u
    if t in ['pump','pumpheat']:
        s.oval(519,984,403,44,NAV,.84)
        for r,c in [(213,'08131f'),(191,'556e83'),(178,'172939'),(151,SKY)]:
            s.dot(688,765,r,c,1,16 if r<213 else 44)
        for j in range(20):
            a=j*tau/20;s.path([(688,765),(688+151*cos(a),765+151*sin(a))],DIM,3,.8)
        s.dot(688,765,29,ICE);s.dot(688,765,15,'203143')
        s.path([(301,940),(449,1012),(600,1007),(688,916)],'071725',24)
        s.path([(301,934),(449,1006),(600,1001),(688,909)],DIM,4)
        Y=515-76*cos(u*4)
        s.bar(300,977,280,31,DIM);s.bar(300,648,32,2*(648-Y),ICE)
        s.bar(300,Y,271,48,ICE);s.bar(300,800,122,346,DIM)
        s.bar(300,800,96,346,'266a8f');s.bar(279,798,15,321,CY)
        a=.12+.85*p if t=='pumpheat' else .24*p
        s.halo(300,790,285,RED,a);s.bar(300,800,113,333,OR,14,a*.62)
        s.arrow(178,480,178,618,SUN,6,.6+.38*sin(4*u))
        s.foot('Công của tay → khí trong ống' if t=='pumpheat' else 'Chuyển động của piston')
    elif t=='bat':
        x=220+200*p;z=abs(q-.46)
        s.oval(x,695,67,202,OR);s.oval(x,695,54,186,'b33051')
        s.bar(x,937,29,161,SUN)
        X=x+111+615*z;Y=713-321*z
        s.halo(X,Y,112,SUN);s.dot(X,Y,42,SUN);s.dot(X-11,Y-11,14,W)
        s.arrow(X,Y-98,X+(-95 if q<.46 else 170),Y-98,ICE)
        s.foot('Mặt vợt đang tiến về phía bóng')
    elif t in ['compress','expand','hit','particles','hotgas','coldgas','gasbox','fixgas','freegas','work','work30','qsign','coolwall']:
        up=t in ['expand','coldgas','freegas','work','work30']
        steady=t in ['qsign','particles','fixgas','gasbox']
        d=p if t not in ['hotgas','coldgas','work30','coolwall'] else 1
        h=290 if steady else 215+171*(d if up else 1-d)
        c=CY if t in ['coldgas','expand','particles','gasbox'] else OR
        piston(s,526,h,392,c,1.52 if c==OR else .88,t in ['fixgas','coolwall'],t in ['fixgas','freegas','work'])
        if t in ['coolwall','qsign']:
            s.flow(565,878,895,878,OR)
            if t=='qsign':s.flow(143,813,465,813,MINT)
        elif not steady or t=='fixgas':
            s.arrow(817,771 if up or steady else 553,817,553 if up or steady else 771,SUN,10)
        msg={'hit':'Va vào thành đang tiến lại','gasbox':'Hệ đang xét là khí','particles':'Chuyển động hỗn loạn','hotgas':'Động năng trung bình tăng','coldgas':'Ít trao đổi nhiệt khi giãn nhanh','compress':'Công nhận vào dương','expand':'Công nhận vào âm','coolwall':'30 J − 10 J = 20 J','qsign':'Nhận nhiệt  +Q      Tỏa nhiệt  −|Q|','fixgas':'ΔV = 0  →  công bằng 0','freegas':'Áp suất gần như không đổi'}
        if t=='work':s.math(r'W=p_{\mathrm{ext}}\,\Delta V')
        elif t=='work30':s.math(r'10^5\times 0.0003=30\ \mathrm{J}')
        else:s.foot(msg[t])
    elif t in ['pair','compare','lock','heatpair']:
        f=1 if t=='compare' else p if t=='heatpair' else 0
        for i,x in enumerate([332,752]):
            piston(s,x,236+136*f*i,263,(OR if not i else SUN) if f else CY,1+f*(.8-.41*i),i==0,f>0)
            thermo(s,x+(-172 if not i else 172),886,310,.26+f*(.66-.2*i),c=RED)
        s.foot('A   Khóa                    B   Tự do' if not f else 'A   +100 J                  B   +100 J')
    elif t in ['firstlaw','signwork','cvcp']:
        s.halo(540,751,364,VIO,.3)
        s.dot(540,749,162,NAV);s.dot(540,749,165,ICE,1,5)
        if t=='cvcp':
            s.num('ΔT',540,749)
            s.flow(146,674,375,674,OR,5);s.flow(146,810,375,810,OR,5);s.flow(708,814,933,814,SUN,3)
            s.label('Cùng độ tăng nhiệt độ',540,483);s.math('c_p>c_V')
        else:
            s.num('ΔU',540,749);s.label('Nội năng',540,522)
            s.flow(145,749,367,749,OR);s.flow(929,749,715,749,CY)
            s.label('Nhiệt',237,686,39,OR);s.label('Công',844,686,39,CY)
            s.label('Q',241,826,52,OR);s.label('A',842,826,52,CY)
            if t=='signwork':s.foot('Nhận công  A > 0     Sinh công  A < 0')
            else:s.math(r'\Delta U=Q+A')
    elif t=='ledger30':
        bars(s,[('Công nhận','+30 J',OR,1),('Trao đổi nhiệt','≈ 0 J',CY,0),('Nội năng tăng','30 J',MINT,1)],q)
        s.foot('Nén nhanh, gần đoạn nhiệt')
    else:
        a=t=='hundredJ'
        bars(s,[('Nhận nhiệt','100 J',OR,1),('Sinh công','0 J' if a else '30 J',CY,0 if a else .3),('Nội năng tăng','100 J' if a else '70 J',MINT,1 if a else .7)],q)
        if t=='budget':s.math(r'Q=\Delta U+W')
        else:s.foot('A   Thể tích không đổi' if a else 'B   Áp suất không đổi')

DRAW={'pump':gas, 'pumpheat':gas, 'gasbox':gas, 'firstlaw':gas, 'particles':gas, 'qsign':gas, 'compress':gas, 'expand':gas, 'bat':gas, 'hit':gas, 'hotgas':gas, 'ledger30':gas, 'coolwall':gas, 'coldgas':gas}
