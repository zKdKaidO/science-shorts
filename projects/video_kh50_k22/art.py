"""A ventral view through glass. Paired valves meet at a ventral slit."""
from math import sin,cos,tau,pi
from core.minh_hoa import sm,mix,A,W,C
from core.visual import vector_layer
THEME=('FF9861','101833')
INK='FFC78C'
ACCENTS={1:['sao biển'],3:['chân ống'],4:['cái khe'],6:['dạ dày'],8:['dạ dày']}
CORAL='FFC07C'
GAUCHE='4AE2CC'
DROITE='FFD070'
def depth(d):
    t=d.t
    with vector_layer(d.img) as v:
        v.rect('0E1527/173B50/0B1227',0,0,1080,1920)
        for j in range(6):
            x=j*300+50*sin(t*.6+j)
            v.shape('8AE2C3/14233D',(x,0),(x+151,0),(x-341,1700),(x-671,1700),a=.084)
        for j in range(8):
            v.oval('384963/101831',j*171,1564+49*sin(j*31),188,72+39*cos(j))
        v.rect('111930/080F23',0,1580,1080,375)
    for j in range(33):
        d.dot((j*173+23*cos(j*13+t*.8))%1080,1510-(j*377+t*16)%1300,2+j%4,'CFDCCB',.21)
def valve(d,x,y,s,r):
    with vector_layer(d.img) as v:
        with v.group(x,y,r,s=s):
            v.shape('8DABBD/343B64/090E29',(0,306),(-67,254,-168,30,-143,-111),(-144,-339,121,-381,148,-168),(196,-8,69,290,0,306))
            v.shape('F5E9C8/8EC5BF/676997',(0,265),(-69,177,-112,16,-118,-116),(-121,-329,126,-337,130,-122),(146,13,74,196,0,265))
            v.shape('567492/DFECDA/9292BE',(0,250),(-86,154,-177,-231,3,-239),(167,-238,98,111,0,250),k=1)
            v.line('EBF7ED',8,(8,241),(-93,80,-133,-199,-14,-239),a=.68)
            v.oval('687394',0,244,21,14)
            v.oval('F8F5D4',21,-145,39,58,a=.23)
def star(d,x,y,s):
    t=d.t
    with vector_layer(d.img) as v:
        with v.group(x,y,.11*sin(t*.85),s=s):
            for j in range(5):
                with v.group(0,0,tau*j/5):
                    z=34*sin(1.37*t+j)
                    v.shape('FFBD71/F38C54/C44F4C',(-94,-86),(-46,-148,z-37,-419,z,-417),(z+58,-397,47,-151,98,-86),(0,46))
                    v.line('F9D59C',5,(0,-111),(z*.25,-253,z,-377),a=.7)
                    for m in range(7):
                        v.oval('FFE2AD/BD5746',z*m*.17+(-1)**m*(26-2*m),-125-38*m,10-m*.91,11-m*.88)
            v.oval('FB9250/D65E46',0,0,129,133)
            for j in range(13):
                v.oval('FFC377/BE4848',81*sin(j*.483),81*cos(j*.483),9,10)

def cut(d,gap,l=1,r=1,evert=0,swallow=0,muscle=0,food=1):
    t=d.t
    g=gap*36
    with vector_layer(d.img) as v:
        # arm cross section, paired yellow ambulacral branches and tube feet
        v.shape('FFD183/F6945F/D45054',(84,902),(108,606,284,574,523,603),(763,605,953,644,991,902),(946,963,913,897,843,853),(745,756,635,725,554,745),(527,744),(391,730,274,826,208,880),(130,947,89,941,84,902))
        for k in range(19):
            x=121+k*45
            v.oval('FFE59B/F5B273',x,632+(x-540)**2*.00088+9*sin(k*3.37),9,11)
        for side,q in [(-1,l),(1,r)]:
            c=GAUCHE if side==-1 else DROITE
            for i in range(6):
                tt=d.t*2.8+side*i
                dist=403-44*i
                bx=540+side*dist
                by=729+dist*dist*.0011
                p=.43-i*.069
                w=1-p
                ex=540+side*(w**3*g+3*w*w*p*(345+g)+3*w*p*p*301+7*p**3+16)
                ey=w**3*948+3*w*w*p*967+3*w*p*p*1282+p**3*1444
                a=sm(q,.04*i,.53+.08*i)
                x=mix(bx+12*sin(tt),ex,a)
                y=mix(by+27+52*(1+sin(tt))*.5,ey,a)
                v.line(c,21,(bx,by),(x+30*side,y-78,x,y))
                v.line('FFEECC',6,(bx-4,by),(x-4+30*side,y-78,x-4,y),a=.83)
                v.oval(c,x,y,20,13)
        v.oval('722446',540,740,52,19)
        # mantle and adductor
        if food>.01:
            with v.group(532,1169,s=max(.01,food)):
                v.shape('FFE896/F6A654/CE5F48',(-112,-138),(-39,-200,111,-121,139,-49),(181,62,70,194,0,217),(-128,149,-185,-88,-112,-138))
                v.oval('FFDB77/FB8957',13,3,104,116)
                for i in range(5):
                    v.line('FFE7A7',5,(-119+i*19,-127),(9+i*22,-67,122,-37+i*23,23,111),a=.75)
        if muscle:
            v.rect('CB5765/B44057',291,1105,498,83,a=muscle)
            for j in range(5):v.line('FFA9A0',5,(299,1112+j*16),(784,1112+j*16),a=muscle)
        for h in (-1,1):
            path=((540+h*g,948),(540+h*(345+g),967,540+h*301,1282,540+h*7,1444))
            v.line('11122A',48,*path)
            v.line('738DB7',34,*path)
            v.line('DDEAD9',11,*path)
        v.oval('929FC2/36304F',540,1447,40,22)
        if evert>.001:
            # narrow proximal sleeve emerges from mouth, distal surface spreads inside
            end=740+319*sm(evert,0,.66)
            y=sm(evert,.66,1)
            v.line('E04573',34,(540,742),(540,end))
            v.line('FFB1AB',10,(533,742),(533,end))
            v.oval('FFA693/D2386B',540,end,16+117*y,19+51*y)
            if y:
                for side in (-1,1):
                    v.line('F3788B',32,(540,1031),(540+153*side*y,1012,540+156*side*y,1056+133*y))
                    v.line('FDC2A9',7,(540,1028),(540+143*side*y,1011,540+152*side*y,1056+122*y))
    if swallow>0:
        for i in range(24):
            z=(d.t*.32+i*.347)%1
            x=540+(1-sm(z,.03,.29))*106*sin(i*2.19)
            y=1157-421*z
            d.dot(x,y,5+4*cos(i)**2,'FFEF7F',swallow)
def pull(d,v):
    for side,c in ((-1,GAUCHE),(1,DROITE)):
        d.arrow(540+side*289,1122,540+side*423,1122,c,10,v,.66+.34*sin(d.t*4)**2)
def show_belly(d):
    d.box(540,1003,916,782,'121E32',1,38)
    d.photo('feet','MikeMurphy · Pittsburgh Zoo',540,984,871,692,1,.033)
def mitt(d):
    t=d.t
    f=sm(t,1.88,5.65)
    y=778+559*f
    with vector_layer(d.img) as v:
        for h in (-1,1):
            v.line('5798D1',34,(540+h*185,664),(540+h*185,1063))
            v.line('F58695',13,(540+h*170,664),(540+h*170,1063))
        v.oval('A96F3B/EEA455',540,1371,302,80)
        p=((355,1063),(355,1089,402,1089,425,1063),(457,1032,418,y,540,y),(662,y,623,1032,654,1063),(677,1089,725,1089,725,1063))
        v.line('70C8EF',34,*p)
        v.line('FFC2AC',14,*[(x[0],x[1]-13) if len(x)==2 else (x[0],x[1]-13,x[2],x[3]-13,x[4],x[5]-13) for x in p])
    d.ball(540,1049+.75*(y-1063),24,'FC6674')
    d.tag('Mặt trong' if f<.5 else 'Lộn ra ngoài',540,816 if f>.5 else 1204,42,'FFC2AC')
def draw(d):
    k,t,u=d.k,d.t,d.u
    depth(d)
    if k==1 or (k==8 and t<6.4):
        j=sm(t,5.8,9.1) if k==1 else 1-sm(t,.3,3.6)
        for side in (-1,1):
            valve(d,540+side*(206+52*j),1024+205*j+9*sin(d.t+side),1.12-.43*j,side*(.25+.43*j+.025*sin(t)))
        if j>.001:star(d,540,778,.54*j)
    elif k==2:
        if t<11.26:
            q=sm(t,.2,5.4)
            with vector_layer(d.img) as v:
                with v.group(629,1128,.37):
                    v.shape('AFBAD0/414864/171633',(-46,223),(-130,66,-196,-278,43,-214),(194,-178,116,122,-46,223))
                    for i in range(4):v.line('ABC0C4',5,(-48,207),(-26+i*19,-106,126-i*51,-165),a=.68)
            star(d,mix(217,589,q),mix(846,1075,q),.71+.25*q)
        else:show_belly(d)
    elif k==3:
        if t<2.5:show_belly(d)
        else:
            cut(d,0,sm(t,7.1,9.29),sm(t,9.93,11.9))
            pull(d,sm(t,11.88,12.9))
            d.tag('Chân ống',540,1496,40,W,1-sm(t,6.5,7.2))
    elif k==4:
        q=sm(t,13.44,15.73)
        cut(d,q,muscle=1)
        pull(d,sm(t,3.21,4.7))
        for side in (-1,1):d.arrow(540+side*173,1150,540+side*35,1150,'FFDBBD',8,1-sm(t,12,14))
        d.tag('Cơ khép vỏ',540,1501,40,CORAL,1-sm(t,12,13))
        d.dot(540,949,82,A,q,5)
    elif k==5:
        q=sm(t,10.95,15.66)
        cut(d,1,evert=q)
        d.dot(540,949,78,A,1-sm(t,4.3,5.2),5)
        a=sm(t,7,8.1)*(1-sm(t,11,12.5))
        d.arrow(540,842,540,768,W,5,a)
        d.tag('Miệng',540,874,38,W,a)
    elif k==6:
        if t<7.45:mitt(d)
        else:
            cut(d,1,evert=.48+.52*sm(t,7.44,11.59))
            d.tag('Dạ dày',540,1513,41,'FFD0B7',sm(t,10.1,10.9))
    else:
        if k==7:
            q=1-sm(t,10.53,13.81)
            cut(d,1,evert=q,food=1-sm(t,1,11),swallow=sm(t,.89,2.55)*(1-sm(t,9.89,11.2)))
        else:
            q=sm(t,6.45,9.28)*(1-sm(t,11,13.18))
            cut(d,1,evert=q,food=1-sm(t,9.24,12.4),swallow=sm(t,9.61,10.83)*(1-sm(t,11.1,12.8)))
            d.dot(540,949,82,A,.58,4)
