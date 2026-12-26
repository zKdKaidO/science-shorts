"""Two identical brush paths, compartments and localized fruit damage."""
from math import *
from core.minh_hoa import sm,mix,A,C,R,G,B,W
from core.visual import vector_layer, stamp
THEME=('FFD38B','182439')
ACCENTS={1:['trái tim'],2:['nước chanh'],3:['bề mặt'],4:['Oxy'],5:['màu sẫm'],6:['chỗ dập'],7:['Vitamin C'],8:['chậm hơn']}
F=[(int(100*sin(i*tau/64)**3),int(-7*(13*cos(i*tau/64)-5*cos(2*i*tau/64)-2*cos(3*i*tau/64)-cos(4*i*tau/64)))) for i in range(65)]
def shape(v,c,s=1,a=1):
    with v.group(0,0,s=s):
        v.shape(c,(0,-234),(-290,-410,-472,-118,-346,138),(-238,385,-152,329,0,300),(143,343,252,361,344,137),(477,-120,288,-397,0,-234),a=a)
def skin(v):
    v.line('654127',28,(0,-220),(10,-286,66,-345))
    v.line('D69C61',6,(-8,-235),(14,-306,60,-349))
    v.shape('D0E86F/42904B/266B54',(15,-276),(-113,-262,-141,-321,-168,-380),(-65,-405,5,-351,15,-276))
    v.line('81B952',6,(14,-274),(-50,-345,-148,-363))
    shape(v,'FF975C/EB3B3A/A42138')
    v.shape('FFFFFF',(-322,-96),(-321,-173,-257,-237,-157,-234),(-240,-186,-270,-113,-286,-34),a=.45)
    for i in range(123):
        x,y=311*cos(i*5)*sqrt(i/123),225*sin(i*5)*sqrt(i/123)
        v.oval('FCE5AB',x,y,i%4+1,i%4+2,a=.30)
def seed(v):
    for x in (-1,1):
        v.oval('D8A05A',x*31,25,31,78,a=.39)
        v.shape('94572B/391B1F',(x*42,-21),(x*56,63,x*37,84),(x*14,89,x*8,37,x*42,-21))
def apple(v,brown):
    if not brown:stamp(v,skin,0,0)
    shape(v,'AF6635/955027/BD723A' if brown else 'FFF8DC/FFE9BD/F9E6A2',.945)
    for j in range(200):
        x,y=320*cos(j*5)*sqrt(j/200),245*sin(j*5)*sqrt(j/200)
        v.oval('733C13' if brown else 'C98C36',x,y,2+j%6,2+j%9,a=.14)
    stamp(v,seed,0,0)
def swab(v):
    v.line('7EA7B7',16,(0,0),(133,-230))
    v.line('5E869D',4,(6,0),(139,-230))
    v.line('A2BCC9',45,(0,0),(17,-30))
    v.line('F7FDFF',37,(0,0),(17,-30))
    v.line('E1EDEE',30,(133,-230),(151,-259))
def knife(v):
    v.shape('789CAB/DFF6F7/A2BECA',(-306,-43),(40,-43),(40,48),(-198,47),(-269,41,-306,-43))
    v.line('FFFFFF',6,(-243,34),(-190,47,42,47))
    v.line('493543',58,(70,0),(242,0))
    for x in (99,217):v.oval('C8DDDD',x,0,9)
def enzyme(v):
    for j,(x,y) in enumerate([(-31,12),(0,32),(35,17),(-43,-12),(43,-10)]):
        v.oval('AEF5D4/4BCCC2/147A89',x,y,21,25)
        v.oval('EAFFF2',x-4,y-9,7,5,.73)
def o2(d,x,y,a):
    for z in [-1,1]:d.ball(x+z*15,y,20,R,a)
def draw(d):
    k,u,t=d.k,d.u,d.t
    if k in (1,2,8):
        p=sm(u,.015,.235) if k==1 else sm(u,.18,.40) if k==2 else 1
        brown=sm(t,d.at-1,d.at+2.7) if k==1 else sm(u,.48,.86) if k==2 else 1
        fade=1-.83*sm(u,.05,.94) if k==8 else brown
        d.glow(540,1000,760,780,'FF8451',.36)
        with vector_layer(d.img) as v:
            with v.group(540,1010,s=1.12):
                stamp(v,apple,0,0,args=(False,))
                stamp(v,apple,0,0,a=brown,args=(True,))
                for m in [-1,1]:
                    x=192*m
                    f=round(p*64)
                    if f>=1:
                        v.line('FFF7CE',35,*[(x+i,j) for i,j in F[:f+1]],a=fade if m==1 else 0)
                        v.line('F8FAFF',13,*[(x+i,j) for i,j in F[:f+1]],a=.44*(1-sm(u,.24,.33) if k==1 else 1-sm(u,.39,.48) if k==2 else 0))
                    if k!=8 or m<0:
                        show=1-sm(u,.235,.33) if k==1 else 1-sm(u,.40,.50) if k==2 else sm(u,.22,.36)*(1-sm(u,.55,.7))
                        X,Y=F[f if k!=8 else round(64*sm(u,.32,.62))]
                        stamp(v,swab,x+X,Y-155*(1-show),s=.83,a=show)
        if k!=1:
            d.tag('Nước lọc',320,1450,39,C,1 if k==2 else sm(u,.15,.31))
            d.tag('Nước chanh',756,1450,39,A,sm(u,.07,.16) if k==2 else 1)
    if k in (3,4):
        rise=sm(u,.19,.4) if k==3 else 1
        zoom=sm(u,.43,.6) if k==3 else 1
        if zoom<1:
            with vector_layer(d.img) as v:
                for j in (130,82,34,0):
                    v.oval('BD362C/8B2230',540,1070+j,385,142,a=1-zoom)
                v.oval('FFE5AA/FFF3CF',540,1070,376,140,a=1-zoom)
                v.oval('BC773B/8C4427',540,1067-302*rise,384,141,a=(1-.82*rise)*(1-zoom))
                stamp(v,knife,mix(1240,-280,sm(u,0,.24)),1040,a=1-zoom)
        if zoom>.01:
            cut=sm(t,d.at-.6,d.at+1.4) if k==4 else 0
            collide=sm(u,.47,.70) if k==4 else 0
            d.box(540,1010,846,526,'FAD09A',zoom,99)
            d.box(540,1010,820,500,'523F37',zoom,92)
            for s in [-1,1]: d.l(540,1010+s*248,540,1010+s*219*cut,'FAD09A',20,zoom)
            for j in range(3):
                x=310+230*collide+12*cos(j*3+t)
                y=825+150*j+10*sin(j+t)
                d.ball(x,y,31,A,zoom)
                with vector_layer(d.img) as v:stamp(v,enzyme,770-230*collide+10*sin(t+j),y+34,1.05,a=zoom)
            if k==4:
                with vector_layer(d.img) as v: stamp(v,knife,580,760+610*cut,1,a=sm(u,.23,.34)*(1-sm(cut,.68,1)))
                ox=sm(u,.74,.99)
                for j in range(5):o2(d,270+133*j,603+ox*(165+88*cos(j*9)),ox)
                d.tag('O₂',540,556,48,R,ox)
            d.tag('Phenol',306,1360,41,A,zoom*(1-collide));d.tag('Enzym',750,1360,41,C,zoom*sm(u,.14,.28)*(1-collide) if k==4 else 0)
    if k==5:
        f=sm(u,.14,.32);group=sm(u,.32,.57); z=sm(u,.57,.77)
        for j in range(5):
            x=190+j*173; y=1000+62*sin(t+j*2)
            o2(d,x,710+f*180,1-f)
            with vector_layer(d.img) as v:stamp(v,enzyme,x,y+59,1.36,a=(1-group))
            X=mix(x,540+64*cos(j*tau/5),group); Y=mix(y,984+64*sin(j*tau/5),group)
            d.ball(X,Y,46,A,1-z); d.ball(X,Y,46,'F68636',f*(1-z));d.ball(X,Y,46,'AC582F',group*(1-z))
        for j in range(7):
            for r in range(4):
                x=163+j*126;y=815+130*r
                d.box(x,y,118,121,'F8DAA8',z,27)
                b=sm(u,.61+.032*abs(j-3),.79+.04*abs(j-3)) if r==0 else 0
                d.box(x,y,118,121,'A9582B',b,27)
                for s in (-1,1):d.ball(x+25*s,y+9*sin(t+s),14,'723526' if b>.5 else 'C8964B',z)
        d.tag('Mặt cắt',540,662,46,A,z)
    if k==6:
        drop=sm(u,.22,.36);cut=sm(t,d.at,d.at+1.7);end=sm(u,.76,.90)
        d.box(540,1340,940,30,'B87757')
        height=845+171*drop-41*sin(pi*sm(u,.36,.5))
        d.glow(540,1300,590,151,A,drop*(1-cut))
        with vector_layer(d.img) as v:
            with v.group(540-230*end,height+113*end,s=.94-.35*end):
                stamp(v,skin,0,0)
                stamp(v,apple,0,0,a=cut,args=(False,))
                for j in range(59):
                    v.oval('824224/AC592E',cos(j*5)*128*sqrt(j/59),206+sin(j*5)*53*sqrt(j/59),22+j%14,26,.61*cut)
            stamp(v,knife,1260-1620*cut,1000,a=sin(pi*cut))
            with v.group(772,1014,s=.54):
                stamp(v,apple,0,0,a=end,args=(False,))
                stamp(v,apple,0,0,a=end,args=(True,))
                v.line('FFF6D8',42,*F,a=end)
        d.tag('Vết dập',310,1434,40,A,cut)
    if k==7:
        p=sm(u,.03,.22);z=sm(t,d.at-.38,d.at+1.4)
        d.l(540,740,540,1280,W,2,.34)
        with vector_layer(d.img) as v:
            v.shape('FFF8A4/FFCD36',(540,526),(437,672,498,705,540,705),(589,704,643,670,540,526))
            for j in (-1,1): stamp(v,enzyme,300+102*j,1030+19*sin(t),1.24)
        for j in [-1,1]:
            d.ball(300+102*j,825+sin(t)*20+65*(1-p),39,A)
            d.arrow(540,690,535+j*204,775,'FFF07D',8,p)
            d.ball(776+87*j,1030-165*z,50,'F7863D',sm(u,.27,.39))
            d.ball(776+87*j,1030-165*z,50,A,z)
        d.arrow(776,1160,776,940,G,9,sm(u,.37,.51))
        d.tag('Chua hơn',300,1230,40,A,p)
        d.tag('Men hoạt động yếu',300,1303,35,C,p,430)
        d.tag('Vitamin C',776,1230,40,G,sm(u,.27,.39))
        d.tag('Về dạng ban đầu',776,1303,35,A,z,421)
        d.tag('Khó tách riêng hai tác dụng',540,1445,39,W,sm(u,.79,.90))
