"""Oil, glass and air. Match interfaces independently of the rubber bulb."""
from math import *
from core.visual import stamp,vector_layer
from core.minh_hoa import sm,mix,A,C,R,G,B,W
THEME=('FFE094','102641')
ACCENTS={1:['bọt'],2:['trong suốt'],3:['vệt sáng'],4:['góc khác nhau'],5:['chiết suất'],6:['phản xạ'],7:['Không khí'],8:['mặt dầu']}
def bulb(v):
    v.shape('FF855D/CF2938/791A32',(-64,93),(-74,45,-102,-56,-51,-96),(-21,-113,25,-113,52,-96),(100,-54,77,41,64,93))
    v.shape('FFCC99',(-60,-34),(-56,-88,-38,-84,-29,-76),(-48,-39,-38,26,-56,20),a=.7)
    v.line('701B35',40,(-68,91),(68,91))
    v.line('E2554E',25,(-67,84),(67,84))
    v.line('F6D0AB',6,(-68,79),(53,79),a=.6)
def lab(d,oil=910):
    d.box(540,1020,877,842,'183F5B')
    with vector_layer(d.img) as v:
        v.shape('FFD777/E79D31/AC6025',(131,oil),(949,oil),(941,1339),(941,1403,883,1403),(199,1403),(137,1403,137,1342))
    for y in range(650,1388,59):
        d.l(139,y,941,y,'733B17' if y>oil else '69B7DE',3,.47)
    for x in range(144,950,60):
        d.l(x,624,x,oil,'69B7DE',3,.43)
        d.l(x,oil,x,1395,'733B17',3,.41)
    with vector_layer(d.img) as v:
        v.line('ABEBF1',12,(118,809),(125,1355),(125,1417,191,1417),(885,1417),(951,1417,951,1352),(961,809))
        v.line('F3FFFF',10,(146,853),(155,1280),a=.49)
        v.line('FDF8A1',7,(137,oil),(943,oil))
def tube(d,x,tip,air,squeeze=0,match=1,oil=910,a=1):
    top=tip-(493 if d.k==8 else 538)
    end=min(tip-67,max(oil,top))
    border=max(end,min(tip-79,oil+air*(tip-79-oil)))
    # The portion below the oil line reveals the cavity, not the outer wall.
    d.rect(x,(top+end)/2,115,max(0,end-top),'AFE9F3',.23*a)
    if border>end:
        d.rect(x,(end+border)/2,78,border-end,'FEFED7',.46*a)
        if air>.96:
            d.poly([(x-40,tip-79),(x+40,tip-79),(x+9,tip-27),(x-9,tip-27)],'FEFED7',.46*a*sm(air,.96,1))
    for s in (-1,1):
        d.l(x+60*s,top,x+60*s,end,'EEFCFF',7,.91*a)
        d.l(x+43*s,top,x+43*s,end,'A7E2EF',4,.7*a)
        d.l(x+40*s,end,x+40*s,border,'733610',6,.91*a*min(1,max(0,border-end)/15))
        d.l(x+34*s,end,x+34*s,border,'FFFEE7',6,.88*a*min(1,max(0,border-end)/15))
        f=(1-.954*match)*a
        d.path([(x+60*s,end),(x+60*s,tip-81),(x+18*s,tip-28),(x+18*s,tip)],'FDFFFF',7,f)
        f=(1-.966*match)*a
        d.l(x+40*s,border,x+40*s,tip-78,'67371C',6,f)
        d.path([(x+40*s,tip-78),(x+9*s,tip-27),(x+9*s,tip)],'67371C',6,max(f,a*sm(air,.92,1)))
    d.l(x-26,top,x-26,end,'FFFFFF',9,.71*a)
    if border>end+1 and air<.99:
        d.path([(x-39,border),(x,border+9),(x+39,border)],'FFF8C6',7,a)
    with vector_layer(d.img) as v:stamp(v,bulb,x,top-75,s=1-.5*squeeze,sy=1,a=a)
def bubble(d,x,y,r,a):
    d.dot(x,y,r,'FFE9B5',.72*a)
    d.dot(x,y,r,'804413',a,4)
    d.dot(x-r*.32,y-r*.4,r*.27,W,a)
def draw(d):
    u,t,k=d.u,d.t,d.k
    if k in (1,2,8):
        lab(d,952 if k==8 else 910)
        if k==1:
            refill=sm(u,.63,.92)
            tip=1310+71*sm(u,.05,.26)
            tube(d,540,tip,1-refill,sm(t,d.at-.61,d.at+1.46)*(1-refill))
            for j in range(5):
                p=sm(t,d.at-.21+j*.62,d.at+2.7+j*.62)
                bubble(d,540+(1 if j%2 else -1)*122*sm(p,0,.3),tip-470*p,14+3*j,sin(pi*p)**.35)
        if k==2:
            tip=1389+9*sin(t*6)*max(0,1-6*u)
            tube(d,540,tip,0,.53*sin(pi*sm(u,.12,.4)))
            p=sm(u,.17,.62)
            bubble(d,540+140*sm(p,0,.3),tip-472*p,31,sin(pi*p)**.33)
        if k==8:
            tip=1381-89*sm(u,0,.21)
            p=sm(u,.19,.38)
            tube(d,540-185*p,tip,sm(u,.73,.91),oil=952)
            tube(d,745,tip,0,match=0,oil=952,a=p)
            d.tag('Gần khớp',355,1480,39,G,p)
            d.tag('Lệch',745,1480,39,A,p)
    if k==3:
        f=sm(t,d.at-.68,d.at+1.95)
        d.box(540,1035,874,761,'D0E8D7')
        for j in range(10):
            y=710+j*72
            d.l(120,y,960,y,'42737C',4)
        for j in range(15):
            x=123+j*60
            X=x+f*61*sin((x-540)/54)*max(0,1-abs(x-540)/161)
            d.path([(x,667),(x,748),(X,834),(X,1310),(x,1388),(x,1400)],'42737C',5)
        for s in (-1,1):
            d.l(540+s*148,695,540+s*148,1372,'37616F',7)
            d.l(540+s*134,695,540+s*134,1372,'FCFFF6',9)
        d.rect(540,1033,294,672,'4FAFBF',.31)
        d.l(456,717,456,1353,'FFFFFF',25,.85+.10*sin(t))
        d.arrow(165,892,426,892,'B53822',9,sm(u,.1,.22))
        d.arrow(906,1262,643,1270,'184B7F',9,f)
        d.tag('Ánh phản xạ',298,1485,39,R)
        d.tag('Vạch lệch',773,1485,39,B,f)
    if k in (4,6):
        same=int(k==6)
        a=1-sm(u,.45,.62) if same else 1
        if a>.01:
            if same:d.box(540,1012,891,765,'B7893E',a,49)
            d.dot(559,1034,353,'B4EAF4' if not same else 'C6964C',.4*a)
            d.dot(559,1034,349,'A1E3ED' if not same else 'F7D179',a*(1-.87*same),7)
            theta=.65+(.19+.16*sin(t*.8))*sm(u,.19,.39)
            x=559-349*cos(theta);y=1034-349*sin(theta)
            d.tag('Dầu' if same else 'Không khí',204,598,38,A,a)
            d.tag('Thủy tinh',532,1244,41,'382413' if same else '0F3247',a)
            d.arrow(100,y,x,y,'FFF289',9,a)
            for j in range(-6,13):
                d.l(x+21*j*cos(theta),y+21*j*sin(theta),x+(21*j+9)*cos(theta),y+(21*j+9)*sin(theta),'FEF9E3',4,a*.64)
            r=theta-asin(sin(theta)*(.992 if same else 1/1.48))
            d.arrow(x,y,x+348*cos(r),y+348*sin(r),'472316',13,.42*a,sm(u,.01,.21))
            d.arrow(x,y,x+348*cos(r),y+348*sin(r),'FFEE7A',9,a,sm(u,.01,.21))
            f=sm(u,.13,.29) if same else sm(u,.67,.84)
            d.arrow(x,y,x-157*cos(2*theta),y-157*sin(2*theta),'FFFFFF',7,f*a*(.15 if same else .95))
            d.dot(x,y,13,W,a)
        if a<1:
            lab(d)
            tube(d,540,1372,1)
            d.tag('Bên trong?',540,1480,41,A,1-a)
    if k==5:
        p=sm(u,.12,.75)
        for j,(name,col,speed) in enumerate([('Chân không',W,1),('Dầu',A,1/1.47),('Thủy tinh',C,1/1.48)]):
            y=764+j*282
            d.tag(name,334,y-99,42,col)
            d.l(180,y,918,y,'7BA5B6',5)
            x=180+738*speed*p
            d.l(180,y,x,y,col,12)
            d.glow(x,y,115,115,col,.68)
            d.ball(x,y,23,col)
        if p>.9:
            x=180+p*498
            d.l(x,1097,x,1273,W,4,sm(u,.73,.87))
    if k==7:
        z=sm(t,d.at-.48,d.at+3.46)
        lab(d)
        tube(d,540,1374,1-z,.49*(1-z))
        bend=1-sm(z,.37,.52)
        points=[(226,934),(498,1097),(580,1146+47*bend),(862,1315+47*bend)]
        d.path(points,'8C4718',18,.77)
        d.path(points,'FFFFDA',9)
        d.arrow(738,1241+47*bend,862,1315+47*bend,'FFFFDA',9)
        d.tag('Không khí',540,1484,42,W,1-sm(z,0,.45))
        d.tag('Cùng là dầu',540,1484,42,A,sm(z,.50,1))
