"""Mexican tetra. The same peach gill plate anchors the macro cut."""
from math import sin,cos,tau,pi
from core.minh_hoa import sm,mix,A,W,C
from core.visual import vector_layer
THEME=('68E6D4','061622')
INK='9DEBDD'
ACCENTS={1:['bị mù'],4:['đường bên'],5:['lông cảm giác'],6:['ba mươi lăm']}

def water(d):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('061622/103A4A/04131F',0,0,1080,1920)
        for i in range(5):
            x=i*318+56*sin(.31*t+i)
            v.shape('559DAF/10334C',(x-120,0),(x-12,0),(x-293,1540),(x-603,1530),a=.09)
        for i in range(10):
            y=1530+105*sin(i*2.5)
            v.oval('224453/071726',i*130-50,y,131,66+64*cos(i*4)**2)
        v.rect('061522/04131F',0,1580,1080,400)
    for i in range(63):
        d.dot((137.3*i+19*sin(i+d.t*.25))%1080,1560-(i*353.4+t*(9+i%11))%1460,1+i%4,'A4E4E5',.12+.1*cos(i+t))

def fish(d,x,y,s,blind=True,scale=0,phase=0):
    t=d.t+phase
    q=sin(7*t)
    g='FFF2D1/F0BB99/B56C63' if blind else '8BBDC7/7799A7/254258'
    g2='DB8D74/FFE8B8' if blind else '477588/BBDFDD'
    with vector_layer(d.img) as v:
        with v.group(x,y+10*sin(1.4*t),.024*q,s=s):
            with v.group(-218,0,s=1-.2*q*q):
                v.shape(g2,(8,-19),(-47,-39,-72,-83,-110,-87),(-104,-51,-83,-19,-91,1),(-100,26,-113,72,-121,83),(-68,79,-24,26,7,20),a=.86)
                for i in [-1,1]:
                    for j in range(3):
                        v.line('FFF6DB',2,(1,16*i),(-65-14*j,(26+20*j)*i),a=.64)
            v.shape(g2,(-65,-61),(-102,-136,-24,-101,61,-72),a=.9)
            v.shape(g2,(-198,20),(-132,55,-88,94,-52,83),(-41,63),a=.85)
            v.shape(g,(-223,-22),(-85,-42,-35,-111,116,-72),(207,-52,214,-6,237,5),(254,13,239,28,223,33),(78,106,23,87,-97,49),(-147,33,-198,20,-223,19))
            v.shape('F8F4DC/B2E5EC',(-218,-9),(36,-52,163,-23,180,-17),(-6,11,-150,6,-218,5),a=.43)
            v.line('FFF7BF',3,(-212,-22),(-85,-42,-35,-111,116,-72),(168,-61,193,-42,203,-26),a=.7)
            v.shape('F9A29E/AE555D' if blind else '6F99B7/224D62',(127,-48),(92,-7,104,39,138,55),(156,50,178,36,153,-26),a=.6)
            v.line('FFEFCC',3,(131,-51),(106,-26,101,22,139,56),a=.7)
            v.line('763E4A',4,(240,16),(211,19,210,7))
            v.oval('A15E57',216,-8,3)
            if not blind:
                v.oval('E4DC9E',183,-20,22)
                v.oval('092030',183,-20,16)
                v.oval('FFFFFF',187,-26,5)
                v.line('16384D',8,(-202,0),(91,2))
            with v.group(102,28,r=.14*q):
                v.shape(g2,(0,0),(-30,-5,-81,22,-98,38),(-60,53,-7,21,0,0),a=.92)
                v.line('FFF8DA',2,(-10,4),(-82,38),a=.65)
            for i in range(19):
                v.oval('FFF6C4',-145+12*i,(-19+14*sin(i*57)),3.1,1.6,a=.65)
            if scale:
                for i in range(14):
                    X=-187+21*i
                    v.oval('025A7A',X,4,6,a=scale)
                    v.oval('83FFEB',X,4,3.8,a=scale)
                for X,Y in [(163,-40),(172,-25),(156,1),(165,28),(197,9),(177,21),(150,-21)]:
                    v.oval('005E69',X,Y,7,a=scale)
                    v.oval('F9D550',X,Y,4.8,a=scale)

def pulse(d,x,y,a,r=1,speed=.56):
    for i in range(4):
        u=(d.t*speed+i*.25)%1
        d.dot(x,y,5+r*u*205,'7FECFB',a*(1-u)**1.35,4)
    d.glow(x,y,205,192,'2EDFD6',.12*a)

def rod(d,x,y,up,a,r=1):
    X=x+7*a*sin(d.t*19)
    with vector_layer(d.img) as v:
        v.rect('4C727C/E3F8FF/79959D',X-11,y-up,22,up,k=1)
        v.rect('40D6CB',X-12,y-64,24,14)
        v.oval('CBD9DA/545E72',X,y,13,10)
    pulse(d,X,y,a,r)

def cells(d,force,cover,signal):
    f=force*sin(3*d.t)
    with vector_layer(d.img) as v:
        v.rect('1A5260/061622',0,1090,1080,515)
        for i in range(11):
            v.oval('2B6173/153748',107*i,1122+12*sin(i),62,55)
        v.oval('418194/122E47',532,1115,324,130)
        with v.group(520,1092):
            v.shape('8CFFF1/42BDDB/277CB6',(-235,5),(-227,-193,-193+f*165,-409,160*f,-408),(163+f*169,-407,220,-226,235,5),a=cover*.57)
            v.line('7DFFEA',5,(-235,5),(-227,-193,-193+f*165,-409,160*f,-408),(163+f*169,-407,220,-226,235,5),a=cover*.94)
            for i in (-150,-50,50,150):
                v.oval('FFEFC3/FEA873/B96362',i,18,44,78)
                v.oval('8F5766',i,38,17,24)
                for j in (-1,0,1):
                    b=i+10*j
                    v.line('FFF0AB',6,(b,-46),(b,-112,b+67*f,-160,b+110*f,-241+j*20))
                    v.oval('FFF0AB',b+110*f,-241+j*20,5)
            v.line('54899E',9,(-150,96),(-150,172,0,142,2,254),(2,370))
            for i in [-50,50,150]:
                v.line('54899E',9,(i,95),(i,160,5,175,2,254))
    if force:
        d.arrow(525-219*f,612,525+219*f,612,C,9,abs(f))
    if signal:
        d.flow([(520,1265),(522,1340),(522,1460)],'FFCB70',3,11,.68,signal)
        d.tag("Xung thần kinh",734,1396,33,'FFDC95',signal)

def draw(d):
    water(d)
    t,u,k=d.t,d.u,d.k
    def go(a,b):return sm(u,a,b)
    if k==1:
        d.glow(390,860,1300,1000,'63D2E9',.27*(1-go(.24,.35)))
        rod(d,847,990,478,go(.14,.2),1.62)
        d.rect(540,950,1080,1920,'02101C',go(.29,.36)*.48)
        f=go(.34,.69)
        fish(d,319+242*f-97*go(.76,.96),1129-115*f,.87+.53*go(.75,.99))
    elif k==2 and u<.34:
        d.box(540,986,900,700,'081F2D',1,38)
        d.photo('tetra','Ltshears · Newport Aquarium',540,993,860,670,1,.044)
    elif k in (2,3,7):
        if k==3 and u>.59:
            q=go(.59,.99)
            fish(d,430+42*q,993,1.24+.67*q,True,go(.76,.92))
            pulse(d,941,957,.82,1.8)
            return
        if k==7 and u>.49:
            fish(d,316,977,2.37,True,1-.79*go(.67,.83))
            d.tag("Cơ quan cảm giác",600,1336,39,A)
            d.l(606,1277,710,1078,A,3)
            return
        d.l(100,1007,950,1007,'68BFCE',2,.54)
        x=815
        for n,y in enumerate((810,1265)):
            dark=k==7 or n==1
            if not dark:d.glow(396,y,780,402,'8FC9ED',.22)
            d.tag((('Hoạt động bình thường','Giảm chức năng')[n] if k==7 else ('Ngoài hang','Trong hang')[n]),321,y-162,35,C if not n else A)
            a=go(.56,.76) if k==2 else 1
            rod(d,x,y,165,a,.84)
            if k==2:f=go(.72,.99)*(.85 if n else .15)
            elif k==3:f=go(.01,.26) if n else .2*go(.42,.67)
            else:f=go(.01,.37)*(.23 if n else 1)
            fish(d,289+270*f,y+31-31*f,.78,dark,(.27 if n else 1) if k==7 else go(.76,.92),n)
    elif k==4 and u<.53:
        fish(d,474,992,1.55+go(.1,.37)*.25,True,go(.06,.2))
        d.tag('Đường bên',416,1311,43,C,go(.34,.41))
        d.l(410,1249,410,1027,C,3,go(.34,.41))
    elif k==4:
        bend=go(.72,.93)*182
        d.glow(520,1200,860,610,'29CBAD',.18)
        with vector_layer(d.img) as v:
            v.oval('558996/1C324C',522,1359,415,116)
            for i in range(-6,7):
                f=sin(3*t+i*.16)*22+bend
                x=510+21*i
                v.shape('CDF289/43BFA8/15787D',(x-14,1304),(x-9,1154,x+f-50,941,x+f+i*18,785+i*i*6),(x+f,999,x+10,1119,x+14,1304))
        d.flow([(200,716),(410,689),(764,692),(928,688)],C,6,10,.5,go(.66,.73))
    elif k==5:
        cells(d,go(.42,.56),go(.2,.34),go(.76,.86))
    elif k==6:
        at=d.when('ba mươi lăm') or 7.54
        z=sm(t,at-.05,at+.4)
        rate=1.75+go(.12,.37)*2+go(.71,.93)*2.2
        d.l(119,1318,926,1318,C,3,.24)
        d.path([(119+i*5,1318+67*sin(i*.042*rate-5*t)) for i in range(162)],C,6)
        rod(d,834,941,315,1,1.12)
        fish(d,310+216*go(.24,.49)-127*go(.79,.96),942,.89,True,1)
        d.tag('≈ 35 Hz',430,674,73,A,z*(1-go(.68,.8)))
    else:
        y=958+41*sin(t*3)
        if u<.23:rod(d,813,977-go(.01,.23)*545,440,1-go(.04,.21))
        if u>.12:
            x=827+18*sin(t*4)
            for i in range(9):
                d.ball(x-8*i+8*sin(t*6+i),y+i*6,16-i,'FFC887',go(.12,.19))
            pulse(d,x,y,go(.16,.26),1.52)
        fish(d,290+216*go(.49,.88),1009,.94,True,go(.34,.48))
