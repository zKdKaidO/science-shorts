"""One batch of pears across three ventilation conditions."""
from math import *
from core.visual import vector_layer, stamp
from core.minh_hoa import sm,mix,A,C,R,G,B,W
THEME=('C9E769','112C32')
ACCENTS={1:['mềm thơm'],2:['ba nhóm'],3:['cả nhóm'],4:['ethylene'],5:['phân tán'],6:['tín hiệu'],7:['lê châu Âu'],8:['phải đo']}
def pear(v,kind):
    color=['EAED86/BCD14F/658C34','FFF798/F8CA40/DF7D26','FFE18C/E69539/B25829'][kind]
    y=-121 if kind==2 else -188
    v.line('935537',16,(0,y+10),(21,y-28,4,y-79))
    v.shape('D2EA64/569747/226438',(12,y-38),(55,y-98,120,y-78,142,y-57),(96,y-13,49,y+6,12,y-38))
    v.line('D7EB7C',4,(10,y-38),(77,y-42,129,y-56))
    if kind==2:
        v.oval(color,0,12,148,140)
        v.oval('844D1D',0,-108,23,8,.56)
    else:
        v.shape(color,(0,-197),(-82,-192,-42,-113,-119,-6),(-175,116,-56,168,0,143),(67,163,169,93,119,-6),(50,-103,84,-192,0,-197))
    for i in range(44):
        x=sin(i*1.7)*sqrt(i/44)
        y=cos(i*1.7)*sqrt(i/44)
        x=x*(138 if kind==2 else 81+y*45)
        v.oval('985B23',x,y*124+15,i%3+1.5,i%3+1.5,.57)
    v.shape('FFFED9',(-100,47),(-117,1,-64,-40,-54,-58),(-65,-16,-88,35,-82,66),a=.34)
def dish(v):
    v.oval('628286/ABF0F4',0,9,182,53)
    v.oval('E8FBFF/A9CED5',0,-3,192,52)
    v.oval('658991/CEEDF3',0,-9,160,37)
def bag(v,kind):
    v.shape('E8BF82/C79156/95562D',(-137,-230),(118,-230),(148,-202),(139,-41),(144,254),(-114,248),(-137,219))
    v.shape('784521',(-137,-225),(-109,-186),(-117,249),(-141,215),(-130,168))
    for y in [-146,21,178]:
        v.line('916037',3,(-105,y+24),(-73,y),(131,y-24),a=.36)
    v.shape('87532D/B87635',(-142,-248),(112,-245),(148,-215),(-104,-216))
    v.shape('FCE2AA/CF975C',(-110,-217),(148,-217),(151,-154),(-107,-155))
    for j in range(3):
        v.line('8F512B',3,(-108,-206+18*j),(141,-198+17*j),a=.48)
    if kind:
        for x in [-79,22,120]:
            for y in [-114,-35,44,123,202]:
                v.oval('FAE6B5',x,y+3,15)
                v.oval('302921',x,y,14)
def scent(v,x,y,t,f):
    for j in range(3):
        X=x-67+67*j
        Y=y+17*sin(j+t*3)
        v.line('FFF7B7',6,(X,Y),(X-31,Y-48,X+24,Y-69,X,Y-115),a=.74*f)
def gas(d,x,y,a=1,size=1):
    d.dot(x,y,16*size,'0B4358',a)
    d.dot(x,y,12*size,C,a)
    d.dot(x-3*size,y-3*size,4*size,W,a)
def draw(d):
    k,u,t=d.k,d.u,d.t
    if k==1:
        lift=sm(t,d.at-.45,d.at+2.42)
        d.box(540,1330,922,32,'825638')
        with vector_layer(d.img) as v:
            stamp(v,dish,285,1260,1.17)
            stamp(v,pear,281,1070,1.35,args=(0,))
            stamp(v,bag,770,1000+89*lift,1.27-.36*lift,a=1-.64*lift,args=(False,))
            stamp(v,pear,771,1090-169*lift,1.26,a=lift,args=(1,))
            scent(v,738,649,t,lift)
        d.tag('Còn cứng',285,1430,42,G,sm(u,.22,.40))
        d.tag('Đã mềm',780,1430,42,A,sm(u,.62,.78))
    if k in (2,3,5,8):
        f=sm(t,d.at-2.55,d.at+.94) if k==2 else 1
        focus=sm(u,.54,.78) if k==8 else 0
        if k==3:
            d.box(540,790,944,22,'C39859')
            d.dot(540,650,106,'FDE6B2');d.dot(540,650,94,'17423F')
            for j in range(12):d.dot(540+82*cos(j*tau/12),650+82*sin(j*tau/12),5,A)
            d.l(540,650,540+64*sin(t*.97),650-64*cos(t*.97),W,7)
            d.l(540,650,540+45*sin(t*.08),650-45*cos(t*.08),A,7)
        if k==8:d.tag('Nếu nhóm giữa mềm trước…',540,616,42,A,1-focus)
        for j in range(3):
            x=215+325*j; y=1085-106*focus
            show=1-focus if j!=1 else 1
            s=.98+.50*focus
            z=sm(u,.61,.69) if k==2 and j==1 else sm(u,.81,.9) if k==2 and j==2 else 1
            with vector_layer(d.img) as v:
                if not j:stamp(v,dish,x,y+134,.78,a=f*show)
                else:stamp(v,bag,x,y-14,s,a=.79*f*show*z,args=(j==2,))
                for m in [-1,1]:
                    dx=m*67*s
                    X=mix(540+(1-j)*246+71*m,x+dx,f)
                    Y=mix(953+m*158,y+43*s,f)+152*sin(pi*f)*(1-j)
                    stamp(v,pear,X,Y,.51*s,a=show,args=(int(k==8 and j==1),))
            d.tag(['Trên đĩa','Túi gấp','Túi có lỗ'][j],x,1410,39,W,f*show*z,273)
            if k==3:
                for m in [-1,1]:
                    d.arrow(x+67*m,876,x+67*m,933+25*cos(t*3+j),W,6,sm(u,.26,.45))
            if k in (5,8):
                for n in range(25):
                    p=(n*.608+t*(.09 if j==1 else .29))%1
                    a=sin(pi*p)**.5*show*sm(u,0 if j==0 or k==8 else .22 if j==1 else .71,.16 if j==0 or k==8 else .57 if j==1 else .92)
                    if j==1:
                        X=x+s*99*sin(t*.91+n*6.1); Y=y+s*(145*cos(t*.74+n*2.3)-8)
                    else:
                        X=x+145*cos(n*8.5)*p
                        Y=y-p*(391 if j==0 else 405)+74*sin(n*5.21)
                        if j==2:
                            X=x+[-79,22,120][n%3]+18*sin(n+p*6)
                            Y=y-395*p-39*sin(n*6.9)
                        if n>8:continue
                    gas(d,X,Y,a,.86*s)
        if k==2:d.tag('Cùng giống • cùng độ già',540,600,41,G,sm(u,.12,.2)*(1-sm(u,.23,.31)))
        if k==3:d.tag('Cùng giờ mỗi ngày',540,1494,40,A,sm(u,.28,.46))
        if k==5:d.tag('Ethylene',540,584,45,C)
        if k==8:
            d.tag('Lượng khí?',540,696,39,C,sm(u,.29,.41)*(1-focus))
            d.tag('Ethylene',540,609,41,C,focus)
    if k==4:
        z=sm(u,.135,.303)
        X=mix(540,308,z)
        d.box(X,993,621-155*z,813-201*z,'D3DE9E')
        d.photo('le','Corn cheese · CC0',x=X,y=993,w=602-156*z,h=795-202*z,zoom=0)
        with vector_layer(d.img) as v:stamp(v,pear,764,1080,1.42,a=z,args=(0,))
        for j in range(12):
            p=(t*.24+j*.71)%1
            gas(d,770+166*cos(j*7.3+t*.4)*p,1140-538*p,sm(t,d.at-1,d.at+1)*sin(p*pi),1)
        d.tag('Ethylene',779,610,49,C,sm(t,d.at-1,d.at+1))
    if k==6:
        loose=sm(t,d.at-.8,d.at+2.74)
        with vector_layer(d.img) as v:
            stamp(v,pear,307,1092,1.58,args=(0,))
            stamp(v,pear,307,1092,1.58,a=loose,args=(1,))
            scent(v,275,724,t,loose)
        for j in range(8):
            p=t*.95+j*tau/8
            gas(d,299+211*cos(p),1060+294*sin(p),.84*(1-.55*loose))
        d.arrow(455,1037,551,1037,C,7,sm(u,.14,.29))
        for j in range(3):
            for m in [-1,1]:
                y=840+j*167; x=766+m*(68+51*loose)
                d.box(x,y,130,158,'D6D957',1,43)
                d.box(x,y,114,140,'687E35',1,37)
                d.box(x,y,95,121,'FEF4AD',1,30)
                d.ball(x-16*m,y-20,16,'C9A943')
            for n in (-1,0,1):d.l(754,y+31*n,778,y+31*n,'C58547',11,1-loose)
        d.tag('Liên kết lỏng dần',759,1390,39,A,loose,427)
    if k==7:
        z=sm(t,d.at-.6,d.at+.86)
        with vector_layer(d.img) as v:stamp(v,pear,284,1035,1.41,args=(2,))
        d.box(760,994,454,687,'CDDC9F',z)
        d.photo('le_usda','Keith Weller · USDA',760,994,436,668,z,0)
        d.arrow(514,875,680,988,C,7,z)
        d.tag('Nhiều giống lê Á',281,1427,37,A,sm(u,.74,.9),436)
        d.tag('Lê châu Âu',759,1427,37,G,z,436)
