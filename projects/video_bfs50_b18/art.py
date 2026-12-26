"""The paper-cup telephone. Keep the anchors attached to the vibrating centers."""
from math import *
from core.minh_hoa import sm,mix,W,A,R,G,C,B
from core.visual import stamp,vector_layer
THEME=('FF9F59','152336')
INK='FFE08D'
ACCENTS={1:['bánh mì'],2:['đáy cốc'],3:['mẩu que'],4:['chùng'],5:['hạt mực'],6:['trực tiếp'],7:['thả ra'],8:['quả trứng']}
def food(v,kind):
    if kind==0:
        with v.group(0,0,r=-.4):
            v.oval('FFDB7E/D58228/904A1D',0,0,123,52)
            v.shape('FFC556/E18D30',(-111,6),(-93,-64,89,-68,116,-8),(72,-4,19,0,-39,12))
            v.line('793B1D',17,(-81,11),(-10,12,70,1,109,-9))
            for j in range(6):
                x=-86+32*j
                v.line('8DC849',12,(x,8-x*.1),(x+17,18-x*.1))
                v.line('FF8F51',8,(x+11,12-x*.1),(x+30,3-x*.1))
            for x in (-61,-8,45):
                v.line('FFE7A6',8,(x,-37),(x+18,-30,x+26,-16))
    elif kind==1:
        v.shape('FFFAD6/B1D9E0/6994BF',(-113,-19),(111,-19),(78,80,46,76),(-51,76),(-87,70,-113,-19))
        v.oval('FDFDFB',0,-16,112,43)
        v.oval('D97C37',0,-18,101,34)
        for j in range(6):
            x=-67+j*21
            v.line('FFF8D9',8,(x,-9),(x-31,-45,x+53,-45,x+28,-9))
            v.oval('8CD33A',x+24,-4,9,6)
        for s in (-1,1):v.line('ECC283',7,(40+12*s,-31),(80+6*s,-119))
    if kind==2:
        v.shape('FFFFE9/DBDADA',(-97,-15),(-67,-100,41,-60,70,-44),(115,-4,92,67,40,68),(-31,70,-130,74,-97,-15))
        v.oval('FFE76A/FFAA00/E97718',10,-4,47,44)
        v.oval('FFF8CC',-1,-25,13,7)
def lip(v):
    v.shape('F6BD87/AE553D',(-51,-79),(-10,-71,15,-54,39,-31),(55,-13,53,-2,32,-1),(57,6,48,21,30,26),(4,45,-18,56,-53,53))
    v.line('E66B65',20,(-32,-21),(-22,-10,9,-12,41,-9))
    v.line('CB4B56',18,(-22,8),(-18,19,13,17,37,6))
    v.line('662438',7,(-24,-11),(4,6,35,-4))
def ear(v):
    v.shape('FFD198/D57951',(-33,-26),(-61,-109,53,-99,62,-41),(69,27,21,42,25,69),(16,110,-43,75,-31,37),(-39,14,-33,-26))
    v.line('A7533B',10,(-17,-22),(-23,-75,41,-73,39,-20),(40,1,5,19,5,45))
    v.line('B4583B',15,(-19,2),(1,-11,10,5,-3,22))
def hand(v):
    v.shape('FFE5B7/F9B876/C97855',(-58,74),(-61,-6),(-63,-33,-43,-40,-28,-27),(-28,-105),(-25,-134,7,-132,8,-106),(8,-49),(33,-57,41,-42,44,-33),(68,-32,72,-13,69,-5),(70,46,48,75))
    v.oval('FCE1B5',-10,-108,12,12)
    v.line('D07948',5,(8,-49),(8,-16))
    v.line('D07948',5,(44,-33),(44,-6))
def shell(v):
    v.shape('F5FEFF/A8D8E2/5281A5',(-99,-118),(93,-78),(102,-69,102,69,93,78),(-99,118))
    v.shape('366080/1C3C54/668CA0',(-99,-104),(83,-67),(83,67),(-99,104))
    v.line('EFFFFF',10,(-97,-106),(-97,110))
    v.line('5294AE',3,(-89,-101),(-89,100))
    v.shape('CDDEE9/5E8DB3',(-93,83),(92,54),(92,76),(-93,115))
    v.line('EBFCFF',6,(-89,98),(86,66))
    v.line('FFFFFF',7,(-99,-113),(92,-74))
    v.line('F7FFFF',8,(-99,-120),(-128,-62,-128,71,-99,119))
    v.line('9DD8F2',4,(-99,-120),(-70,-72,-70,62,-99,119),a=.73)
    for j in range(4):
        x=-41+27*j
        v.line('ADD8E9',3,(x,83-.2*x),(x,97-.2*x),a=.63)
def cup(d,x,y,side=1,s=1,off=0,peg=1,slide=0,a=1):
    with vector_layer(d.img) as v:
        with v.group(x,y,s=s*side,sy=s):
            stamp(v,shell,0,0,a=a)
            v.line('193650',25,(92,-64),(96,-19,96,23,92,64),a=a)
            v.line('EDFAF5',14,(94,-74),(94+2*off,0,94,74),a=a)
            v.oval('27475D',94+off,0,8,a=a)
            xx=80+off-slide
            v.line('EB944A',18,(xx,-43),(xx,43),a=peg*a)
            v.line('FFDE89',7,(xx-3,-42),(xx-3,40),a=peg*a)
            v.line('FFD967',6,(xx-7,0),(100+off,0),a=peg*a)
            v.line('BA6237',6,(xx-8,-6),(xx+9,6),a=peg*a)
def ripple(d,x,y,dr,a,s=1):
    for j in range(3):
        p=(d.t*1.44+j/3)%1
        points=[(x+dr*(41+84*p)*s*cos(h*.065),y+(42+121*p)*s*sin(h*.065)) for h in range(-10,11)]
        d.path(points,C,5,a*(1-p))
def pins(d,x,y,s,off,t,reverse=0,a=1):
    for i in range(7):
        x0=-76+22*i
        u=-1 if reverse else 1
        for j in (-1,0,1):
            d.dot(x+s*(x0+off*cos(t-u*i*.89)),y+(42-x0*.052)*j,5.5,C,a)
def wire(d,x1,x2,y,bend=0,phase=0,active=0,hold=0,mark=0,reverse=False):
    pts=[]
    for i in range(41):
        p=i/40;q=1-p if reverse else p
        level=sin(phase-14*q)*active*sm(q,0,.12)*(1-sm(q,.9,1))
        level*=1-sm(q,.45,.55)*hold
        pts.append((mix(x1,x2,p)+8*level,y+bend*4*p*(1-p)))
    d.path(pts,'F6D77B',7)
    if active:
        for j,(x,h) in enumerate(pts[1:-1]):
            d.dot(x,h,7 if j%2 else 5,W,.9)
            p=(j+1)/40
            r=1-p if reverse else p
            pulse=sm(cos(phase-14*r),.56,1)*active*(1-sm(r,.45,.55)*hold)
            d.dot(x,h,14,A,pulse)
    d.dot(*pts[20],18,'762A2B',mark)
    d.dot(*pts[20],12,R,mark)
def draw(d):
    t,u,k=d.t,d.u,d.k
    if k==1:
        z=sm(u,.5,.68)
        p=sm(u,.37,.49)
        with vector_layer(d.img) as v:
            stamp(v,lip,163,1020,1.29)
            stamp(v,ear,907,1020,1.42)
            stamp(v,food,269,762,1.34,args=(0,))
            stamp(v,food,803,760,1.24,a=p,args=(1,))
        ripple(d,215,1017,1,1-z,1.23)
        d.tag('Bánh mì',271,898,39,A)
        d.tag('Bún',817,898,39,C,p)
        d.tag('?',802,757,82,W,1-p)
        for s in (-1,1):cup(d,542+s*232,1285,-s,.86,peg=0,a=z)
        for j in range(4):d.orbit(542+9*j,1285,77,58,'F8D474',z,6)
    if k==2:
        y=991
        p=sm(u,.09,.24); tap=sm(t,d.at+.22,d.at+1.8);z=sm(u,.58,.73)
        v0=sin(14*t)*8*sm(u,.23,.36)
        d.path([(155,y-124),(169,y-163),(891,y-163),(910,y-117)],A,8,p)
        for x,s in [(259,1),(819,-1)]:
            cup(d,x,y,s,1.1,off=v0 if s==1 else 0,peg=0)
            X=x-106*s
            d.l(X,y-130,X,y+124,A,13,p)
            d.dot(X,y-119,12,'F8A333',p)
        ripple(d,47,y,1,sm(u,.21,.33))
        with vector_layer(d.img) as v:
            stamp(v,hand,344+v0,1395-279*tap,1.02,r=.02,a=tap)
        d.glow(364+v0,y,69,129,A,z*(.5+.4*sin(t*14)))
        d.tag('Vành cốc',797,721,40,A,p)
        d.arrow(872,748,924,841,A,6,p)
        d.tag('Đáy rung',672,1223,43,C,z)
        d.arrow(568,1204,406,1036,C,7,z)
    if k==3:
        p=sm(u,.07,.23);q=sm(u,.27,.4)
        z=sm(t,d.at-.28,d.at+1.55)
        wide=sm(u,.64,.79)
        x=mix(342,212,wide);y=1033;s=mix(1.83,1,wide)
        left=x+94*s
        cup(d,x,y,1,s,peg=q,slide=64*(1-z))
        if p<1:
            d.l(x-96*s,y-113*s,x-96*s,y+113*s,A,14,1-p)
        cup(d,862,y,-1,1,peg=1,a=wide)
        d.l(mix(954,left-81*s+66*s*z,p),y,mix(976,769,wide),y,'FFD971',8)
        d.tag('Que chặn',365,682,41,A,q*(1-wide))
        d.arrow(399,723,x+(16+64*z)*s,949,A,7,q*(1-sm(wide,.02,.3)))
        d.arrow(574,1220,747,1220,A,8,z*(1-wide))
        d.tag('Giữa hai đáy',531,1360,42,C,wide)
    if k==4:
        z=sm(u,.64,.88)
        x=335-142*z;y=979
        shake=sm(u,.24,.36)*(1-sm(u,.61,.76))*sin(9*t)
        cup(d,x,y,1,off=13*shake);cup(d,1080-x,y,-1,off=1.1*shake)
        wire(d,x+94+13*shake,1080-x-94-1.1*shake,y,(224+26*shake)*(1-z))
        with vector_layer(d.img) as v:stamp(v,hand,x+207+12*shake,997,.83,r=-1.65,a=sm(u,.18,.34)*(1-sm(u,.55,.64)))
        d.tag('Chùng',540,1345,44,A,1-sm(z,.43,.66))
        d.tag('Căng',540,1345,44,C,sm(u,.85,.91))
        for s in (-1,1):d.arrow(540+161*s,754,540+(161+138*z)*s,754,C,9,sm(u,.58,.71))
    if k in (5,6,7,8):
        back=k==8
        y=1022
        phase=t*10
        a=sm(u,.2,.32) if k==5 else 1
        pressure=a*sin(phase)*9
        b=sm(u,.39,.52) if k==5 else 1
        hold=(sm(u,.20,.27)*(1-sm(u,.37,.42))+sm(u,.51,.56)*(1-sm(u,.625,.684))) if k==7 else 0
        off=b*sin(phase-14)*9*(1-.85*hold)
        for s in [1,-1]:
            x=540-s*298
            near=(s==1)!=back
            delta=pressure if near else -off
            cup(d,x,y,s,off=delta)
            h=1 if near else sm(u,.08,.28) if k==6 else .35 if k==5 else 1
            pins(d,x,y,s,5 if near else 4*b*(1-.85*hold),phase if near else phase-14,not near,h)
            with vector_layer(d.img) as v:
                stamp(v,lip if near else ear,x-157*s,y,s*.71,sy=.71,a=.96)
        xa=242+94+(pressure if not back else -off)
        xb=838-94-(-off if not back else pressure)
        wire(d,xa,xb,y,phase=phase,active=b,hold=hold,mark=sm(u,.68,.81) if k==5 else 1,reverse=back)
        if k==5:
            d.tag('Đáy giấy',281,782,40,C,a)
            d.arrow(290,818,329,930,C,7,a)
            p=sm(u,.42,.58)
            d.arrow(371,931,710,931,A,8,p)
            d.tag('Chấm mực',540,1282,43,R,sm(u,.68,.77))
            d.arrow(540,1236,540,1070,R,7,sm(u,.68,.77))
        if k==6:
            ripple(d,906,y,1,.85,.58)
            d.tag('Đường qua dây',540,1211,42,A)
            p=sm(u,.49,.66)
            points=[(98+884*j/60,y-310*sqrt(max(0,sin(pi*j/60)))) for j in range(61)]
            d.path(points,C,6,p)
            d.arrow(*points[-3],*points[-1],C,6,p)
            d.tag('Qua không khí?',540,640,42,C,p)
        if k==7:
            for s in (-1,1):
                d.box(540,y+(107-81*hold)*s,96,48,'CCDDE8',1,13)
                d.box(540,y+(149-81*hold)*s,41,66,'719ABF')
            d.tag('Giữ',540,677,42,R,sm(hold,.53,.98))
            d.tag('Thả',540,677,42,G,1-sm(hold,.04,.46))
            p=sm(u,.43,.56)
            with vector_layer(d.img) as v:
                stamp(v,food,339,1391,.90,a=p,args=(0,))
                stamp(v,food,749,1391,.88,a=p,args=(1,))
            d.tag('?',540,1394,51,A,p)
        if k==8:
            d.arrow(697,906,379,906,A,9,sm(u,.17,.29))
            d.tag('Đổi chiều',540,777,41,C,sm(u,.26,.42))
            with vector_layer(d.img) as v:
                stamp(v,food,391,1360,1.24,a=sm(u,.68,.83),args=(0,))
                stamp(v,food,713,1354,1.16,a=sm(u,.86,.96),args=(2,))
