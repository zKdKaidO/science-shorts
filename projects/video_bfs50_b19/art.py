"""Air column. Every comparison preserves tube length and displays the plug.
Particle motion is longitudinal with the fundamental's displacement node at the plug.
"""
from math import pi,tau,sin,cos,exp
from core.minh_hoa import sm,mix,W,C,A
from core.visual import vector_layer
THEME=('7AF2DC','061928')
INK='FFE289'
ACCENTS={1:['tiếng gió'],2:['cao độ'],3:['thổi mạnh'],4:['ngắn đi'],5:['cộng hưởng'],6:['rung được'],7:['hai thanh bìa'],8:['trầm nhất']}
MINT='80EADC'
GOLD='FFD879'
SUN='F87D52'
BLUE='70C4FD'
T=678
D=638
L=574
S=L*13/22
COL=(182,361,540,719,898)
DEPTH=(418,L,S,496,360)
def fx(k,t,n,why,level=-27):
    return dict(khung=k,t_hh=t,am='mau:'+n+'.wav',can='dau',muc=level,ly_do=why)
SFX=[fx(1,6.57,'breath','Luồng khí thổi thẳng qua ống, chưa khép đáy.',-30),
     fx(2,5.07,'deep','Luồng hơi lướt qua mép, đáy được giữ kín.',-26),
     fx(3,5.42,'breath','Thổi mạnh quá, mất âm ổn định.',-30),
     fx(4,4.82,'short','Cùng một ống với cột không khí ngắn hơn.',-26),
     fx(6,12.34,'deep','Ống bên trái còn cột khí dài.'),
     fx(6,14.85,'short','Ống phải có cột khí ngắn.'),
     fx(8,7.12,'deep','Sau khi mở bìa, ống có cột khí dài nhất được thổi lại.',-26)]

def bench(d):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('0B142C/0B3041/051A27',0,0,1080,1920)
        v.rect('7E674E/3F3034/111B2C',0,1413,1080,506)
        for j in range(6):
            v.line('DA9762',3,(-108+j*196,1413),(-415+j*297,1917),a=.22)
    for j in range(25):
        d.dot(111+866*((j*.39+.01*t)%1),593+(j*173.71+t*2)%786,2+j%3,MINT,.18)
    d.glow(480,942,510,556,'53C8DB',.14)
def clay(v,x,y,r,a):
    with v.group(x,y,s=r/85):
        v.oval('983856',0,42,80,17,a=a)
        v.rect('E96C45/FF9153/A83837',-80,2,160,41,a=a,k=1)
        v.oval('FFC986/F78556',0,0,80,13,a=a)
        v.line('FFE699',5,(-62,1),(-45,-7,-17,-6),a=a)
        for j in range(3):
            v.line('AA493A',3,(3+j*19,21),(11+j*19,25,10+j*19,32),a=.66*a)
def tube(d,x,length=None,r=85,a=1,dy=0,hi=0,tint=MINT,fit=1):
    if not a:return
    y=T+dy
    if hi:
        d.glow(x,y+length/2,2*r,339,tint,.24*hi*a)
    with vector_layer(d.img) as v:
        with v.group(x,y):
            v.oval('2B7475/9DE7E0',0,D,r,19,a=a)
            v.oval('0F3441/174A53',0,D,r-9,13,a=a)
            v.rect('3E8587/163847/44969C',-r,0,2*r,D,k=1,a=.86*a)
            v.rect('31757A/093243',10-r,0,2*r-20,D,a=.77*a)
            if length is not None:
                v.rect(tint,10-r,0,2*r-20,length,a=(.14+hi*.2)*a*fit)
                clay(v,0,length+166*(1-fit),r,a*fit)
            for s in (-1,1):
                v.rect('DDFFF5/92F1DD/BDF1FB',r*s-4,1,8,D-2,a=.83*a)
            v.rect('D8FFFF/54CAC4',-r+14,14,9,D-26,a=.55*a)
            v.rect('99E9F5',r-16,12,4,D-28,a=.72*a)
            v.oval('EEFFF6/89EAD7',0,0,r+4,24,a=a)
            v.oval('061420/143448',0,-3,r-7,17,a=a)
            v.line('FFFFFF',4,(-r+3,-6),(-r*.4,-27,2,-20),a=.92*a)
def column(d,x,l,c=MINT,opacity=1):
    if not opacity:return
    b=T+l
    d.l(x,T,x,b,c,6,opacity)
    for y in (T,b):
        d.l(x-22,y,x+22,y,c,6,opacity)
        d.dot(x,y,6,W,opacity)
def mouth(d,x,y,a):
    if not a:return
    with vector_layer(d.img) as v:
        with v.group(x,y,s=.83):
            v.shape('EEA469/FFD597/BB6D58',(-307,-98),(-233,-155,-167,-133,-140,-132),(-128,-105,-102,-92,-53,-76),(-30,-50,-88,-57,-76,-42),(-55,-22,-47,-18,-16,-17),(-10,21),(-54,37,-46,58,-41,87),(-19,136,-121,153,-164,141),(-308,119,-375,12,-307,-98),k=1,a=a)
            v.oval('DE774F',-196,12,74,78,a=.38*a)
            v.line('BE714E',4,(-203,-90),(-211,-53,-222,-28,-238,21),a=.39*a)
            v.oval('944741',-78,-62,15,5,a=.81*a)
            v.shape('A8394C/FD876B',(-115,-7),(-38,-30,-27,-38,-3,-16),(5,-4,-39,-6,-115,-7),a=a)
            v.shape('FFA979/BC4642',(-113,-1),(-52,0,3,3,-8,14),(-30,49,-60,26,-113,-1),a=a)
            v.line('992F31',5,(-113,-5),(-53,-4,-18,-2),a=.8*a)
def finger(d,x,u):
    if u<=0:return
    with vector_layer(d.img) as v:
        with v.group(x+311*(1-u),T+D+57+112*(1-u)):
            v.line('BC6B46',99,(728,15),(127,10),(-55,8))
            v.line('F3AB72',95,(728,2),(130,-5),(-63,-5))
            v.oval('FFE4BB/E48564',-50,-6,57,30)
            for j in range(2):
                v.line('D88054',5,(92+j*14,-38),(78+j*15,0,85+j*14,24))
def jet(d,x,power=1,angle=0,opacity=1):
    y=T-17
    if not opacity:return
    mouth(d,x-86,y,opacity)
    for j in range(4):
        points=[]
        for m in range(13):
            z=m/12.
            dx=415*z
            h=angle*z*104+(.5*sin(22*d.t)+j-1.5)*z*(27*power)+12*z
            points.append((x-81+dx,y+h+sin(16*z-7*d.t+j)*13*z*power))
        d.flow(points,BLUE if j%2 else W,6,5,1.03*power,.76*opacity)
def ring(d,x,y,c,power=1,amount=1):
    if amount<=0:return
    for j in range(3):
        g=(d.t*.77+j/3)%1
        r=43+g*163
        pts=[(x+cos(.72-.08*i)*r,y+sin(.72-.08*i)*r) for i in range(19)]
        d.path(pts,c,5+power*3,amount*(1-g)**.67)
def particles(d,x,l,color,amount=1,power=1):
    # Displacement and pressure changes are a quarter cycle apart in time.
    angle=tau*d.t*.86*L/l
    for j in range(13):
        z=j/13
        y=T+z*l+31*power*cos(.5*pi*z)*sin(angle)
        for i in range(3):
            d.dot(x+(i-1)*31,y,6+(i==1),color if i!=1 else W,.88*amount)
    d.dot(x,T+31*power*sin(angle),12,GOLD,amount)
def drawing(d,x,l,y,c,strength=1,air=0):
    d.l(x-132,y,x+132,y,'D0F4EE',3,.40)
    pts=[]
    for j in range(86):
        t=j/85.
        phase=tau*(3.2*t-1.09*d.t)*L/l
        amp=mix(sin(phase),.43*sin(phase*5.21)+.61*cos(phase*2.2)+.23*sin(phase*7),air)
        pts.append((x-129+t*258,y+strength*amp*44*sin(pi*t)**.33))
    d.path(pts,c,6,.98)
def rail(d,x,y,w,a=1):
    if a<=0:return
    with vector_layer(d.img) as v:
        v.rect('DC9649/B76B46/763E33',x-.5*w,y-29,w,58,a=a)
        v.rect('FFDC97',x-.5*w,y-29,w,7,a=a)
        for j in range(5):
            xx=x+(j-2)*179
            v.rect('F6D889/CB783E',xx-28,y-33,56,67,a=.75*a,k=1)
            v.line('FFE6AA',3,(xx-14,y-25),(xx-14,y+18),a=a)
def row(d,t,reveal=False):
    if not reveal and t<3.04:
        q=sm(t,.22,1.41)*(1-sm(t,1.51,2.74))
        tube(d,540,mix(S,L,q),r=72)
        column(d,676,mix(S,L,q),GOLD)
        return
    h=1 if reveal else sm(t,7.1,10.8)
    test=1 if reveal else sm(t,12.02,14.77)
    sl=1 if reveal else sm(t,14.14,16.58)
    opened=sm(t,6.09,7.15) if reveal else 0
    for j,x in enumerate(COL):
        m=1 if reveal or j==2 else sm(t,3.08+abs(j-2)*.51,4.91+abs(j-2)*.62)
        tune=sm(t,7.49+.36*j,9.29+.42*j)
        z=DEPTH[j] if reveal else mix(L if j!=2 else S,DEPTH[j],tune)
        if j==0:z+=(1-test)*h*42
        if j==3:z-=(1-test)*h*55
        on=opened*(j==1) if reveal else (1-sm(abs(t-(11+j*.74)),.09,.46))
        if j==1:d.glow(x,T+195,154,375,GOLD,on*.44)
        tube(d,x,z,72,m,-76*(1-m),on,GOLD if j==1 and reveal else MINT,h if j!=2 else 1)
        if on:
            particles(d,x,z,GOLD,on,.8)
            if not reveal:d.arrow(x-43,T-91,x+64,T-26,W,6,on)
        if reveal:
            d.tag(str(j+1),x,T-72,39,GOLD if j==1 and opened>.4 else W)
            if j==1:
                column(d,x+88,z,GOLD,opened)
                d.dot(x,T+z+22,84,GOLD,opened,5)
    if sl:
        rail(d,540-884*(1-sl),758,906,sl)
        rail(d,540+884*(1-sl),925,906,sl)
    if reveal:
        cover=sm(t,0,.82)*(1-opened)
        if cover:
            with vector_layer(d.img) as v:
                with v.group(540,1100+530*(1-cover),.105*(1-cover)):
                    v.rect('E4AF68/A96B41/693942',-469,-235,938,497,a=cover)
                    v.rect('F6D391',-469,-241,938,12,a=cover)
                    v.rect('F6D391',-465,-231,12,478,a=.68*cover)
                    for sign in [-1,1]:
                        v.oval('EBA072/DB7348',469*sign,2,63,84,a=cover)
                        v.oval('FCE3BA/F1AA77',442*sign,-15,26,47,a=cover)
            d.tag('Ống nào trầm nhất?',532,1097,56,'261F37',cover)
        d.tag('Cột khí dài nhất',511,1431,43,GOLD,opened,bg='0B1E30')

def draw(d):
    k,t=d.k,d.t
    bench(d)
    x=522
    if k==1:
        wind=sm(t,4.42,5.56)*(1-sm(t,7.49,9.71))
        close=sm(t,9.71,11.23)
        if t<4.8:
            for h in (-2,-1,1,2):
                f=1-sm(t,2.94,4.6)
                tube(d,x+192*h,dy=36*sin(t*1.67+h*.53),a=.46*f,r=71)
        tube(d,x,dy=8*sin(t*1.45)*(1-sm(t,2.87,4.56)))
        if wind:
            for i in range(5):
                offset=(i-2)*18
                pts=[(x+offset*(.55+j*.057)+sin(8*t+2*j+i)*6,547+83*j) for j in range(12)]
                d.flow(pts,BLUE if i%2 else W,8,5,.53,wind)
        finger(d,x,close)
        d.arrow(824,1193,636,1311,GOLD,8,close*(1-sm(t,11.73,13.44)))
        jet(d,x,1,.5,sm(t,12.6,14.31))
    elif k==2:
        f=sm(t,10.63,12.61)
        e=sm(t,3.88,5.15)
        p=1-sm(t,7.59,9.37)
        tube(d,x,L,fit=f,hi=e*p)
        finger(d,x,1-sm(t,9.75,11.22))
        jet(d,x,.98,.39-.41*e,p)
        particles(d,x,L,MINT,e*p)
        ring(d,x+131,T+125,GOLD,amount=e*p)
        d.tag('Nút đất mềm',790,1132,40,GOLD,f)
        d.arrow(726,1171,613,1259,GOLD,7,f)
    elif k==3:
        s=sm(t,.17,1.07)
        v=sm(t,2.63,3.14)*(1-sm(t,3.99,4.62))
        j=sm(t,4.02,5.01)
        stop=1-sm(t,7.31,9.16)
        f=sm(t,12.94,14.78)
        tube(d,461,L,hi=.61*stop)
        particles(d,461,L,MINT,(1-j)*stop,1.4)
        jet(d,461,1+s*.76,.17,stop)
        ring(d,593,805,GOLD,2.5,(1-j)*stop)
        if stop:
            drawing(d,795,L/(1+v*2),1028,GOLD,.39+s*1.54,j)
            d.tag('Mạnh hơn' if j<.5 else 'Tiếng gió',790,1208,40,GOLD,stop)
        d.dot(461,T+L+21,96+9*sin(t*5),GOLD,f,5)
        d.arrow(790,1122,581,1227,GOLD,9,f)
    elif k==4:
        u=sm(t,1.15,2.42)
        v=sm(t,.15,1.12)*(1-sm(t,2.49,3.59))
        f=sm(t,3.63,4.27)*(1-sm(t,5.53,6.07))
        z=mix(L,S,u)
        a=sm(t,5.78,6.75)
        stretch=sm(t,9.29,11.41)
        if v:
            y=T+z+36+159*(1-v)
            with vector_layer(d.img) as lay:
                lay.rect('EFA25B/FFDC96/AC774B',x-17,y,34,1488-y,a=v,k=1)
                lay.oval('EFB981',x,y,17,6,a=v)
        tube(d,x,z,hi=u*.6)
        if v:
            d.l(x,T+z+49+159*(1-v),x,max(1311,T+z+49+159*(1-v)),'ECB874',27,.91*v)
        jet(d,x,1,.1,f)
        particles(d,x,z,GOLD,f)
        ring(d,x+140,T+117,GOLD,amount=f)
        if a:
            d.rect(x,T+L+22,149,40,BLUE,.42*a)
            for i in range(9):d.l(x-80+18*i,T+L,x-72+18*i,T+L,BLUE,5,a)
            d.tag('Trước',229,1287,38,BLUE,a)
            d.tag('Sau',829,T+z+19,38,GOLD,a)
            column(d,x-150,L,BLUE,a)
            column(d,x+150,z,GOLD,a)
            d.l(x-150,T+L,x-80,T+L,BLUE,4,a)
            d.l(x+82,T+z,x+149,T+z,GOLD,4,a)
            d.arrow(x+131,T+L-8,x+131,T+z+36,W,7,stretch)
    elif k==5:
        jet_a=1-sm(t,3.86,5.22)
        b=sm(t,3.81,4.74)*(1-sm(t,10.95,12.03))
        u=sm(t,2.4,3.91)*(1-b)
        amp=.46+.54*sm(t,9.3,13.14)
        tube(d,x,S,hi=amp)
        jet(d,x,.97,.07,jet_a)
        if b:
            progress=max(0,t-4.18)*.84
            for j in (0,):
                phase=progress%4
                z=1-abs(phase%2-1)
                y=T+z*S
                c=GOLD if phase<2 else BLUE
                sign=1 if phase%2<1 else -1
                xx=x+155
                d.arrow(xx,y-24*sign,xx,y+25*sign,c,9,b)
                for j2 in range(3):
                    d.l(x-65,y+j2*11-11,x+65,y+j2*11-11,c,8,b*(.93-.16*j2))
            d.tag('Nén' if phase<2 else 'Giãn',787,y,41,c,b)
        particles(d,x,S,MINT,u,amp)
        ring(d,x+140,789,GOLD,amp,u)

    elif k==6:
        for j,(xx,c,l) in enumerate(((314,BLUE,L),(744,GOLD,S))):
            active=1-sm(abs(t-(14.85 if j else 12.34)),.17,1.25)
            tube(d,xx,l,hi=active,tint=c)
            column(d,xx+125,l,c,sm(t,6.71,8.35))
            particles(d,xx,l,c)
            d.l(xx-64,T+l,xx+64,T+l,GOLD,6,1-sm(t,2.39,3.16))
            if 2<t<6.49:
                op=sm(t,2.23,3.33)*(1-sm(t,5.68,6.46))
                for h in (-1,1):
                    d.arrow(xx-110,T,xx-110,T+57*h,W,6,op)
            if t>7.25:
                drawing(d,xx,l,1371,c,.94)
                d.dot(xx,T+25,109,c,active,5)
            d.tag('Cao hơn' if j else 'Trầm hơn',xx,1463,39,c,sm(t,12.24+j*2.5,13+j*2.5),bg='0B2131')
    elif k==7:row(d,t)
    else:row(d,t,True)
