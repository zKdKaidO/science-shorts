"""Plan view. Shot travels north, forward motion defines the air's relative speed."""
from math import sin,cos,pi,tau
from core.minh_hoa import sm,mix,A,W,C
from core.visual import vector_layer
THEME=('8CF4D8','061D2C')
INK='91EFCE'
ACCENTS={1:['ngoặt vào trong'],2:['rẽ ngang'],4:['không khí'],6:['sang phải'],7:['lực Magnus'],8:['đảo chiều xoáy']}
DARK='101C36'
GOLD='FFC574'

def pitch(d):
    with vector_layer(d.img) as v:
        v.rect('071F2E/155741/0F2832',0,0,1080,1920)
        for i in range(6):
            v.rect('041531',i*212-80,0,105,1920,a=.19)
        v.line('CBECD9',6,(0,700),(1080,700),a=.65)
        v.line('CBECD9',6,(144,700),(144,1080),(934,1080),(934,700),a=.64)
        v.line('CBECD9',6,(281,700),(281,869),(808,869),(808,700),a=.64)
        for i in range(14):
            v.line('CBECD9',3,(311+35*i,587),(311+35*i,698),a=.67)
        for i in range(4):
            v.line('CBECD9',3,(311,591+i*27),(765,591+i*27),a=.74)
        v.line('F0F9EC',13,(311,698),(311,583),(766,583),(766,698))
        for x in (312,765):v.oval('FFFFFF',x,698,14,14)
        v.oval('E8F1DA',540,990,7,7)
def ball(d,x,y,r,spin=0,stripe=False):
    d.glow(x,y+11,r*1.22,r*1.22,'071121',.68)
    d.ball(x,y,r,'E9F5F1')
    with vector_layer(d.img) as v:
        with v.group(x,y,spin,s=r/100):
            pts=[(29*cos(i*tau/5),29*sin(i*tau/5)) for i in range(5)]
            v.shape('1B2842/020B1F',*pts)
            for i in range(5):
                with v.group(0,0,i*tau/5):
                    v.line('58657B',2,(21,0),(60,0))
                    v.shape('324061/09132C',(56,0),(77,26),(95,15),(95,-15),(77,-26))
                    v.line('636E82',1.7,(77,26),(55,52),(49,84))
            if stripe:
                v.line('213453',27,(2,-98),(2,98))
                v.line('FFFEF0',12,(2,-98),(2,98))
            v.oval('FFFFFF',-46,-35,23,11,a=.19)
def boot(d,x,y,r):
    with vector_layer(d.img) as v:
        with v.group(x,y,r):
            v.rect('E6EFDC/718C96',-21,49,48,77)
            v.shape('FBA34B/D84F35',(-35,92),(-33,41,-62,-14,-24,-44),(19,-63,42,-29,34,6),(27,46,61,114,-14,107))
            for j in range(4):v.line('FFE5B2',5,(-22,12*j),(19,12*j-5))
def shot(d,f,dir=1,compare=False):
    # Leftward force for a counterclockwise rotating ball. Initial aim is held fixed.
    t=d.t
    x0=496
    delta=328
    bend=165
    def pos(v,h):
        return x0+delta*v-bend*v*v*h,1451-786*v
    for i in range(16):
        d.l(*pos(i/16,0),*pos((i+.49)/16,0),W,5,.65)
    if d.k==1 and t<8.25:
        q=sm(t,1.25,5.74)
        a=sm(t,.05,1.44)*(1-sm(t,6.88,8.25))
        for i in range(16):
            v=i/16
            d.l(*pos(v,0),*pos(v+.033,0),GOLD,9,a*sm(q,v,v+.055))
        d.dot(*pos(q,0),17,GOLD,a,6)
        d.dot(765,699,35,W,a*sm(t,4.77,5.63),4)
    if compare:
        d.path([pos(i/50,1) for i in range(51)],C,6,.77)
    d.path([pos(f*i/47,dir) for i in range(48)],GOLD if dir<0 else C,9)
    x,y=pos(f,dir)
    if d.k==1:
        with vector_layer(d.img) as v:
            with v.group(434-25*sin(t*.89),801):
                v.line('DA764A',31,(-114,-55),(-48,0),(48,0),(114,-55))
                v.oval('FFC160/D2663A',0,0,69,33)
                v.oval('5B3A35/1D1622',0,-4,35,33)
                for i in (-1,1):v.oval('EEE6D7',113*i,-55,20,21)
        if f<.31:boot(d,x0+37,1524-34*sm(t,6.59,7.86),.13)
    ball(d,x,y,55-14*f,-f*21*dir)
    if d.k in (2,7) and f<.94:
        d.arrow(x-49,y,x-221,y,GOLD,10,sm(f,.19,.41))
def air(d,sign=1,stagger=1,point=0,force=0):
    t=d.t
    x,y=540,932
    r=182
    # Marker angle from top. On the left, the moving wall travels with the relative airflow.
    for side in (-1,1):
        stop=pi*.6-side*stagger*sign*.36
        for z in range(3):
            h=r+14+z*37
            pts=[(x+side*(76+z*69),590),(x+side*(86+z*63),674)]
            for j in range(15):
                a=mix(.60+.116*z,stop,j/14)
                pts.append((x+side*h*sin(a),y-h*cos(a)))
            xl,yl=pts[-1]
            for j in range(1,12):
                u=j/11
                pts.append((xl+sign*stagger*172*u+8*u*sin(5*t-j+z),mix(yl,1428,u)))
            d.flow(pts,C,n=6,r=6,speed=.29,a=.97-.17*z)
            if not z and point>0:
                d.dot(xl,yl,16,GOLD,point)
                d.dot(xl,yl,30,GOLD,point,4)
    for j in range(3):
        d.arrow(x-21+145*j-145,585,x-21+145*j-145,702,C,6,.78)
    ball(d,x,y,r,-t*sign*1.27,True)
    if d.k==5:
        for side in (-1,1):
            q=sm(t,4.21,4.89) if side<0 else sm(t,7.32,7.87)
            x1=x+side*147
            d.arrow(x1,y+58*side,x1,y-58*side,DARK,17,q)
            d.arrow(x1,y+58*side,x1,y-58*side,GOLD,10,q)
            d.tag('Xuôi' if side<0 else 'Ngược',x+side*390,y,41,GOLD,q)
    if force:
        d.arrow(x-43*sign,y,x-407*sign,y,GOLD,17,force)
        d.arrow(x+12*sign,1217,x+252*sign,1399,C,13,force)

def draw(d):
    k,t=d.k,d.t
    with vector_layer(d.img) as v:
        v.rect('061523/103647/091527',0,0,1080,1920)
    if k in (1,2) or (k==7 and t>9.18) or (k==8 and (t<3.01 or t>9.93)):
        pitch(d)
        if k==8 and t<3.01:shot(d,sm(t,.22,2.86))
        elif k==8:shot(d,sm(t,10.03,17.7),-1,True)
        elif k==7:shot(d,sm(t,9.42,16.92))
        elif k==2:shot(d,sm(t,2.56,10.91))
        else:shot(d,sm(t,7.61,12.59))
    elif k==3:
        for j in range(2):
            x=276+j*511
            q=sm(t,2.13+j*2.22,7.53+j*2.2)
            y=1165-q*356
            d.l(x,662,x,1305,C,2,.29)
            d.arrow(x+84*j,1314,x+84*j,1119,GOLD,7,1-q)
            boot(d,x+84*j,1419-84*sm(t,1.4+2.22*j,2.13+2.22*j),0)
            ball(d,x,y,147,-j*max(0,t-4.42)*2.21,True)
            d.tag('Lệch tâm' if j else 'Gần tâm',x,607,39,C if j else W,sm(t,1.39+j*2,2.1+j*2))
    elif k==4 and t<9.35:
        x=540
        y=1315-542*sm(t,1.34,8.91)
        for i in range(15):d.l(540,675+i*51,540,702+i*51,C,4,.5)
        ball(d,x,y,127,-t*1.75,True)
        d.tag('Không có không khí',540,1491,42,W)
    elif k==4 and t<13.61:
        d.box(540,998,924,698,'09192A',1,39)
        d.photo('wind','Hầm gió · NASA Ames',540,1001,891,640,1,.027)
    elif k==4:air(d,1,.3)
    elif k==5:air(d,1,.26,sm(t,12,14))
    elif k==6:air(d,1,sm(t,1.04,7.93),sm(t,.85,1.65))
    elif k==7:
        air(d,1,1,.38,sm(t,.54,2.12))
        d.tag('Lực Magnus',197,824,39,GOLD,sm(t,6.99,8.16),bg='112237')
    else:air(d,-1,1,1,sm(t,6.8,7.89))
