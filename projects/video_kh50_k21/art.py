"""Phoeniconaias. A pink and graphite bill links the marsh to the food web."""
from math import sin,cos,tau,pi
from core.minh_hoa import sm,mix,A,W,C
from core.visual import vector_layer
THEME=('FE987D','14192F')
INK='FFC5AB'
ACCENTS={1:['cục bông xám'],2:['mỏ cong'],4:['carotenoid'],5:['lông mới'],7:['cam đỏ']}
PINK='FF9781'
GREY='DBDFE3'
def marsh(d,y=1200):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('090F21/233654/DA7376',0,0,1080,y)
        v.oval('FFC99E/FF7671',804,y-90,170,170,a=.61)
        v.shape('1D2D42',(0,y),(0,y-51),(178,y-132,252,y-114,438,y-45),(690,y+75,890,y-115,1080,y-76),(1080,y+55),(0,y+55))
        v.rect('29576B/12293C/091529',0,y,1080,1920-y)
    for j in range(32):
        x=(43*j+30*sin(.9*t+j))%1080
        d.l(x-37,y+11+(j*111)%372,x+21,y+11+(j*111)%372,'FFB49B' if x>640 else C,2+j%3,.25)
    for j in range(15):
        d.dot(71*j,220+40*sin(j+t*.5)+j*38,2,'fff6d1',.24)
def bill(v,shade,young=False):
    if young:
        v.shape('808B9D/383754',(18,-15),(68,-9,87,4,101,15),(87,34,54,29,17,18))
        v.line('202738',3,(20,11),(68,20,94,16))
    else:
        v.shape(shade,(8,-33),(48,-32,59,-15,96,-8),(116,-1,113,23,118,39),(121,74,99,96,87,96),(89,66,80,43,35,32),(7,21))
        v.shape('514665/151830',(85,-9),(129,-5,131,85,87,96),(89,65,79,52,63,42),(84,31,80,9,85,-9))
        v.line('22263B',3.5,(32,17),(97,24,96,51,89,91))
        v.line('F7D8B6',4,(84,-2),(111,-2,118,24,117,40),a=.45)
        v.oval('723541',51,-1,10,3)
    v.oval('262035',7,-8,11,11)
    v.oval('FFCF77',7,-8,8,8)
    v.oval('081122',9,-8,5,6)
    v.oval('FFFFFD',10,-11,2.5,2.5)
def chick(d,x,y,s):
    t=d.t
    with vector_layer(d.img) as v:
        with v.group(x,y,s=s):
            for i in (-1,1):
                a=9*sin(6*t)*i
                v.line('A0919B',11,(24*i,37),(32*i+a,112),(32*i+16+a,115))
            for j in range(12):
                v.oval('CDD5D6/828B99',70*cos(j*.524),44*sin(j*.524),42,35)
            v.oval('F5F6EF/BBC4CA/7C8595',-2,2,112,79)
            v.oval('C3C6CD/7E8895',-24,8,63,40)
            with v.group(54,-42,.085*sin(2*t)):
                v.oval('EDEDE6/A5ADB6',0,-32,49,73)
                v.oval('FFFDF4/B1B6BB',15,-83,62,62)
                with v.group(33,-80):bill(v,GREY,True)
def bird(d,x,y,s,p=1,tilt=0,phase=0):
    t=d.t+phase
    base,feather,light=[('FFE9D9/FFCEBC/DE8493','FFCCB3/A95F78','FFF4DF'),('FFDED4/FF9B99/E55267','FF897A/C13250','FFC4AC'),('FFC09F/F9664E/D83D45','F7695E/BA2332','FFA48D')][p]
    with vector_layer(d.img) as v:
        with v.group(x,y,s=s):
            for i in (-1,1):
                v.line('FF998B' if i==1 else 'B85C6A',14,(33*i,59),(37*i-16,202),(35*i+4,380),(35*i+46,382))
                v.oval('EA7183',37*i-16,206,11,16)
            v.shape('31324B/171426',(-195,-28),(-264,60),(-108,66),(-71,5))
            v.oval(base,0,0,193,94)
            v.shape(base,(-242,24),(-141,-108,23,-150,106,-46),(127,77,-95,72,-242,24))
            for i in range(6):
                h=-197+34*i
                v.shape(feather,(h,42+3*i),(h+68,-53,h+171,-63,h+155,-10),(h+153,23,h+62,58,h,42+3*i))
                v.line(light,3,(h,42+3*i),(h+36,34,h+81,2),a=.67)
            bend=17*sin(t*.91)
            hx,hy=212+tilt*72+bend,-326+tilt*566+10*sin(t*1.47)
            neck=((119,17),(308,-90+200*tilt,10,-205+230*tilt,hx,hy))
            v.line('EB6878' if p else 'DF96A3',58,*neck)
            v.line(light,45,*neck)
            with v.group(hx,hy,.12*sin(t)+tilt*1.66):
                v.oval(base,0,0,64,56)
                with v.group(19,0):bill(v,'FFEEC9/E7ABB6')
def algae(d,x,y,s=1):
    t=d.t
    with vector_layer(d.img) as v:
        for i in range(3):
            with v.group(x+s*73*cos(i*2.1+t*.4),y+s*62*sin(i*2.1+t*.4),t*.39+i*1.2,s=s):
                v.oval('A6ED99/39846C',0,0,61,38)
                v.oval('25785F',-8,2,43,25)
                v.oval('B3E099',-13,-6,14,10)
                for j in range(3):v.oval('FFD483/F17C48',-23+j*19,11-9*j,7,7)
                v.line('9AF2C2',2,(55,0),(79,-12,95,22,131,13*sin(5*t+i)))
def shrimp(d,x,y,s=1):
    t=d.t
    with vector_layer(d.img) as v:
        with v.group(x,y,.18*sin(t),s=s):
            for i in range(10,-1,-1):
                xx,yy=-97+22*i,-62+i*i*1.3
                for j in (0,1) if i<8 else (0,):
                    v.line('FDCD8B',4,(xx,yy),(xx-18+22*cos(6*t+i+j),yy+59+j*8))
                v.oval('FFEDB3/F69F66/D66A53',xx,yy,33-1.48*i,42-2.4*i)
            v.line('E66A45',9,(-100,-61),(30,-71,79,-8,113,64))
            v.shape('FDCD8B/F2845B',(113,67),(180,91),(153,129),(124,124))
            v.oval('312839',-118,-70,12,12)
            v.oval('FFFFFF',-113,-75,4,4)
            for j in (0,1):v.line('FFD8AE',3,(-118,-51),(-160,-48,-191,-111+j*111,-245,-79+j*122))
def cup(d,q=1):
    with vector_layer(d.img) as v:
        v.shape('C7F0D8/74BBAB',(273,713),(803,713),(749,1321),(331,1321),a=.21)
        v.shape('A4B678/205462',(296,896),(785,896),(746,1313),(335,1313),a=.83)
        v.oval('ABC776/5A9578',540,896,245,46)
        for i in (-1,1):
            v.line('C8EAE4',8,(540+267*i,714),(540+209*i,1321),a=.74)
        v.oval('8EC4C6',540,1320,212,22)
    d.orbit(540,713,268,40,'D7FAFA',.76,6)
    for j in range(43):
        d.dot(540+178*cos(j*4+d.t*.1),912+(j*67)%350+15*sin(j+d.t*.8),2+j%4,'EBD19D',.48)
    if q>0:
        d.dot(560,1021,377*q,'16384C')
        d.dot(560,1021,377*q,'A2E3D3',1,8)
        algae(d,560-107*q,1021-106*q,q*1.2)
        shrimp(d,560+96*q,1021+92*q,q*1.04)
def feather(d,x,y,size,col):
    with vector_layer(d.img) as v:
        with v.group(x,y,.14*sin(d.t*.9),s=size):
            v.shape('FFF0D8/'+col,(0,0),(-84,-55,-169,-276,0,-433),(124,-315,146,-105,0,0))
            for i in range(10):
                y=-23-i*33
                dx=91*sin((i+2)*.25)
                for side in (-1,1):
                    v.line('FFF3D7',4,(0,y),(side*dx*.59,y-17,side*dx,y-60),a=.62)
            v.line('FFF1C8',8,(0,49),(0,-369))

def draw(d):
    k,t,u=d.k,d.t,d.u
    marsh(d,1170 if k not in (4,5) and not(k==6 and t>=6.33) else 1732)
    if k==1:
        q=sm(t,5.59,9.75)
        bird(d,298-83*(1-q),1006,1.06+.38*(1-q),1,.15*(1-q))
        x=490+228*q
        chick(d,x,1275+7*sin(t*6),1.36+.3*sm(t,11.2,14))
        for xx in (300,721):d.orbit(xx,1397,137+15*sin(3*t),12,'F3C8AA',.6,3)
    elif k==2:
        if t<4.9:
            chick(d,425,1150,2.06+.044*t)
        elif t<11.58:
            d.box(540,991,900,735,'132037',1,37)
            d.photo('pair','Vidhari911 · CC BY 4.0',540,973,868,650,1,.042)
        else:
            bird(d,278,1014,1.06,1,sm(t,14.44,16.6))
    elif k==3:
        if t<5.9:
            bird(d,278,1014,1.06,1,.44+.56*sm(t,.55,2.62))
            with vector_layer(d.img) as v:v.rect('378692/0F2936',0,1167,1080,513,a=.42)
            algae(d,795-283*sm(t,2.3,5.7),1334,.41*(1-.9*sm(t,4.7,5.9)))
            for j in range(3): d.orbit(614,1175,144+17*j+20*cos(t*3+j),14+8*j,C,.64,3)
        else: cup(d,sm(t,10.61,12.9))
    elif k==4:
        if t<7.64:
            algae(d,540-256*sm(t,4.2,6.1),967,1.58)
            d.tag('Carotenoid',468-196*sm(t,4.2,6.1),1284,46,A,sm(t,1.65,2.44))
            if t>4.8:
                with vector_layer(d.img) as v:
                    with v.group(751,995,.46,s=max(.01,sm(t,4.8,6.3))):
                        for j in (-1,0,1):
                            v.line('7EDC9F',21,(0,-143),(68*j,-242))
                        v.shape('FFA84C/DC582E',(-90,-85),(-110,-203,104,-203,92,-88),(58,120,28,180,0,222),(-62,114,-76,-12,-90,-85))
                        for j in range(5):
                            v.line('FACC80',6,(-81+13*j,-81+j*43),(-15,-68+j*43))
        else:
            q=sm(t,10.36,12.1)
            shrimp(d,676-323*q,1074+103*q,1.47-.54*q)
            algae(d,280+151*sm(t,8,10)-172*q,1020-215*q,.85-.65*sm(t,8,10)+.58*q)
            if q:
                bird(d,702,1013,.69,2)
                d.flow([(340,842),(464,847),(582,935),(684,1009)],A,5,9,.33,q)
                d.flow([(447,1163),(545,1140),(588,1082),(684,1009)],A,5,9,.33,q)
    elif k==5:
        if t<5.95:
            with vector_layer(d.img) as v:
                v.shape('FEF5E3/BBC2CE',(148,1062),(805,978),(933,1232),(281,1321))
                for i in range(9):v.line('5C7196',3,(159+i*71,1070-9*i),(283+i*71,1312-9*i),a=.21)
                if t>1.16:v.oval('FF946D/DF3F4C',512,1149,189*sm(t,1.16,3.1),65*sm(t,1.16,3.1),a=.88)
            d.ball(504,708+412*sm(t,.28,1.2),37*(1-sm(t,1.13,1.65)),PINK)
            if t>3.3:feather(d,744,1068,max(.01,sm(t,3.3,5.1)),GREY)
        else:
            q=sm(t,8.1,10.2)
            shrimp(d,295,846,1-.9*sm(t,6.1,8.7))
            with vector_layer(d.img) as v:
                v.shape('F09978/994456',(256,887),(242,1006,363,877,386,1021),(393,1123,347,1201,160,1153),(112,1085,243,1108,218,1004),(218,887))
                v.line('FFC9A1',22,(185,1154),(132,1224,187,1248,319,1248),(404,1248,396,1310,319,1310),(210,1310),(154,1338,213,1377,304,1377))
            d.flow([(227,1250),(436,1250),(561,1302),(751,1320)],A,6,11,.23,q)
            d.tag('Hấp thu',350,1437,36,A,q)
            q=sm(t,12,17.15)
            d.glow(744,1219,204,316,PINK,.43*q)
            feather(d,748,1265,.22+1.11*q,'F4595C')
            d.tag('Lông mới',756,1437,36,PINK,q)
    elif k==6:
        if t<6.33:
            bird(d,350,994,1.09,0,1-sm(t,1.82,5.5))
            shrimp(d,728-129*sm(t,.3,2),1312,max(.002,.43*(1-sm(t,1,2.25))))
        else:
            for j,(x,y) in enumerate([(256,1253),(509,1210),(769,1253)]):
                r=sm(t,6.23+1.68*j,8.64+1.68*j)
                feather(d,x,y+32*sin(t+j),1.12*(.11+abs(2*r-1)),GREY if r<.5 else ['FFA991','F96272','EB543E'][j])
            d.tag('Qua nhiều lần thay lông',540,1445,41,W,sm(t,7.4,8.5))
    elif k==7:
        for i in range(3):
            bird(d,207+285*i,984+76*i,.62+.033*sin(.71*t+i),i,.09*i+.15*(1+sin(t*.9+i)),2*i)
        if t>3.5:
            for j,val in enumerate(['Loài','Tuổi','Sắc tố','Thức ăn']):
                d.tag(val,198+227*j,1450,35,[W,W,A,W][j],sm(t,3.4+j*1.39,3.91+j*1.39))
    else:
        if t<7.94:
            for i in range(6):
                s=.44+.16*(i//3)+.04*cos(t*.7+i)
                bird(d,174+309*(i%3)+39*(i//3),888+207*(i//3)+24*cos(t*.69+i),s,(i*2)%3,.5+.45*sin(t*.57+i),i)
        elif t<14: cup(d,sm(t,9.82,11.8))
        else:
            bird(d,278,956,1.1,1,.14+.25*sm(t,14,17))
            chick(d,704,1245+7*sin(3*t),1.63)
