"""Heat can cross the gap between two vessels. Blood cannot."""
from math import sin, cos, tau, pi
from core.minh_hoa import sm,mix,W,A,C
from core.visual import vector_layer
THEME=('9ADFFF','0A1831')
INK='A7E6FF'
ACCENTS={1:['đôi tất sưởi'],2:['túi ấm'],3:['oxy'],4:['nhiệt'],7:['ngược dòng']}
HOT='FF775E'
COOL='6FCBFF'
def temp(z):
    return ''.join('%02X'%round(mix(a,b,max(0,min(1,z)))) for a,b in zip((255,101,59),(81,191,255)))
def winter(d):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('071632/133953/5097A7',0,0,1080,1470)
        v.shape('A5D0DA/678AA1',(0,1028),(201,793),(419,1147),(824,955),(966,756),(1080,904),(1080,1508),(0,1508),a=.38)
        v.shape('CEEDFF/407697',(0,1361),(338,1201),(494,1343),(807,1233),(1080,1255),(1080,1488),(0,1488))
        v.rect('5281A2/31526F/0E263E' if d.k==2 else 'CAECF8/6E9FBE/182E4C',0,1212 if d.k==2 else 1393,1080,744)
        for i in range(8):v.line('5785A5',4,(153*i-125,1394+19*(i%3)),(153*i-177,1498),(153*i-99,1515),a=.38)
    for j in range(40):
        d.dot((531*j+14*t+32*sin(t*.8+j))%1080,(277*j+39*t)%1390,2+j%4,'FAFFFF',.32)
def penguin(d,x,y,s,warm=0):
    t=d.t
    with vector_layer(d.img) as v:
        with v.group(x,y,s=s):
            v.oval('56779C',26,311,257,29,a=.47)
            for h in (-1,1):
                with v.group(80*h,258):
                    v.shape('FFBE86/D17D6D',(-53,-20),(-35,36),(103,46),(75,22),(17,11),(9,-36))
                    for i in (-1,0,1):
                        v.line('5F4150',5,(58,i*5+31),(94+i*7,41))
                    if warm>.001:
                        v.shape('FF886B/C3394C',(-53,-31),(-63,8,-48,59,10,56),(130,68,130,20,82,18),(40,-3),(29,-48),a=warm)
                        v.line('FFE6CB',15,(-62,-11),(38,-24),a=warm)
            with v.group(0,0,.026*sin(t*2.13)):
                v.shape('283554/060D23/101932',(-74,-246),(-138,-150,-262,79,-141,222),(-88,292,77,282,140,215),(239,71,149,-132,123,-268))
                v.shape('FAF9E5/FAF5E8/70A6C3',(111,-209),(-41,-81,-60,178,35,255),(222,211,216,-127,111,-209),k=1)
                with v.group(-98,-91,-.12+.21*cos(2*t)):
                    v.shape('3B4A66/060E26',(-12,0),(-128,107,-199,267,-189,284),(-140,281,96,66,28,2))
                    v.line('657D98',4,(-7,1),(-84,79,-180,245,-181,274),a=.65)
                with v.group(35,-245,.09*sin(2*t)):
                    v.oval('304661/071228/070C1C',0,-38,131,133)
                    v.shape('26334F/11182C',(89,-85),(119,-69,217,-64,235,-35),(121,-12),(109,18))
                    v.line('BA6554',6,(113,-39),(219,-35))
                    v.oval('F4F7ED',70,-78,19,19)
                    v.oval('151934',71,-77,14,14)
                    v.oval('BEE6EE',75,-83,5,5)
def bags(d):
    t=d.t
    for j,x in enumerate((294,764)):
        y=1075-129*(1-sm(t,3.4,5.04))
        c=HOT if not j else COOL
        with vector_layer(d.img) as v:
            with v.group(x,y):
                v.shape('D6E8E9/'+c,(-152,-192),(-132,-125,-236,101,-129,137),(130,137),(236,92,132,-109,152,-192))
                v.rect('90D5DC/447198',-162,-196,324,42)
                v.line('FFFFFF',8,(-118,-98),(-158,69,-132,78),a=.65)
                for i in range(4):v.line('D3F3ED',3,(-148,-190+9*i),(148,-190+9*i),a=.65)
        d.tag('Ấm' if not j else 'Mát',x,y,56,'162238')
        for n in (-1,0,1):
            dt=(.75*t+.27*n)%1
            d.arrow(x+n*80,1219,x+n*80,1219+(.3+.69*dt)*(168-j*103),A,12,sm(t,5,6)*(.5+.5*sin(dt*pi)))
    d.tag('Cùng một tấm lạnh',540,1461,39,W)

def loop(d,x=540,y=687,scale=1):
    k,t=d.k,d.t
    join=sm(t,2.01,4.24) if k==4 else float(k>=5)
    conduct=sm(t,9.54,11.95) if k==4 else float(k>=5)
    a=sm(t,6.3,7.4) if k==3 else 1
    b=sm(t,10,12.48) if k==3 else 1
    base=y+619*scale
    x1=x-(220-114*join)*scale
    x2=x+(220-114*join)*scale
    delta=x2-x1
    d.glow(x,y+297*scale,491*scale,611*scale,'0A152F',.8)
    d.box(x,y+328*scale,811*scale,846*scale,'0A1831',.94,61)
    d.tag('Thân',x,y-49*scale,round(42*scale),W)
    d.tag('Bàn chân',x,base+86*scale,round(39*scale),W)
    with vector_layer(d.img) as v:
        with v.group(x,y,s=scale):
            e=delta/scale/2
            v.line('8ABEE0',89,(-e,544),(-e,658,e,658,e,544),a=b)
            v.line('2B5275',73,(-e,544),(-e,658,e,658,e,544),a=b)
            for side,alpha in ((-1,a),(1,b)):
                v.rect('FF9C81/BBBBCC' if side==-1 else 'BCBCD3/92D5F4',e*side-46,0,92,547,a=alpha)
                v.rect('542936' if side==-1 else '153356',e*side-36,0,72,549,a=alpha)
    for i in range(4):
        v=(t*.173+.25*i)%1
        xx=x1+v*delta
        yy=y+(544+85*4*v*(1-v))*scale
        d.dot(xx,yy,14*scale,temp(.65+.29*v),b)
    for side,xx,alpha in ((-1,x1,a),(1,x2,b)):
        for j in range(8):
            v=(j/8-t*side*.133)%1
            z=.7*v if side<0 else .29+.71*v
            c=temp(mix(0 if side<0 else 1,z,conduct))
            d.ball(xx,y+546*v*scale,16*scale,c,alpha)
        ox=xx+side*102*scale
        d.arrow(ox,y+(280+135*side)*scale,ox,y+(280-135*side)*scale,HOT if side<0 else COOL,8*scale,alpha)
    if conduct>0:
        for i in range(4):
            u=(t*1.27+i*.217)%1
            yy=y+(88+i*123)*scale
            d.arrow(x1+46*scale,yy,x2-48*scale,yy,A,8*scale,conduct,.61+.39*u)
        d.tag('Nhiệt',x,y+23*scale,max(28,round(31*scale)),A,conduct)
    if k in (5,6):
        f=sm(t,.7,9.4) if k==5 else 1-sm(t,1.74,12.94)
        z=.7*f if k==5 else .29+.71*f
        px=x1 if k==5 else x2
        py=y+543*f
        d.glow(px,py,97,97,temp(z),.56)
        d.ball(px,py,33,temp(z))
        d.dot(px,py,38,W,1,4)
        d.tag('Máu đi' if k==5 else 'Máu về',px+(-195 if k==5 else 195),py,34,W)
    if k==7:
        d.tag('Trao đổi nhiệt ngược dòng',x,1510,38,'132E50',sm(t,4.39,6.07))

def draw(d):
    k,t,u=d.k,d.t,d.u
    winter(d)
    if k==1:
        if t<8.02:
            penguin(d,466,1037,1.14,sm(t,.74,2.14)*(1-sm(t,4.82,6.48)))
            for j in range(3):
                d.arrow(382+91*j,1414,382+91*j,1552,A,8,sm(t,6,7),.49+.48*sin(t*3+j)**2)
        else:
            d.box(540,990,939,707,'0A1831',1,34)
            d.photo('adelie','Jason Auch · CC BY 2.0',540,971,898,599,1,.04)
    elif k==2:
        bags(d)
    elif k==3 and t<6.38:
        penguin(d,479,1037,1.14)
        x=557+7*sin(3*t)
        d.flow([(533,976),(512,1112),(544,1227),(x,1344)],HOT,6,13,.27,.96)
        d.tag('O₂',735,1220,46,W,sm(t,4.07,5.15))
    elif k<8:
        loop(d)
    else:
        if t<4.56:
            d.box(540,990,939,707,'0A1831',1,34)
            d.photo('adelie','Jason Auch · CC BY 2.0',540,971,898,599,1,.042)
        elif t<14.52:
            penguin(d,218,1164,.74)
            loop(d,704,832,.69)
        else: penguin(d,486,1037,1.14)
