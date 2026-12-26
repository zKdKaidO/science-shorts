"""Bàn nâng có vít sau lưng sàn. Chiều cao đo từ mốc của đai ốc."""
from core.minh_hoa import *
THEME=('5BECD9','081E2B')
ACCENTS={1:['cả bàn'],2:['vạch đỏ'],3:['đai ốc'],4:['cùng quay'],5:['nhích lên'],6:['một vòng'],7:['ma sát'],8:['con dốc dài']}
steel='8DB4BD'
dark='224754'
light='CCEBEC'
red='FF624D'
def go(d,phrase,u,span=1.4):
    t=d.when(phrase)
    if t is None:t=d.end*u
    return sm(d.t,t-.14,t+span)

def car(d,x,y,s,theta=0,turn=0,travel=0,color=red):
    # Đế và hai cặp bánh nằm cùng mặt phẳng. Xoay xe trong mặt phẳng sàn.
    def P(X,Y,Z=0):
        m=X*cos(turn)-Z*sin(turn)
        n=Y+.23*(X*sin(turn)+Z*cos(turn))
        return x+s*(m*cos(theta)-n*sin(theta)),y+s*(m*sin(theta)+n*cos(theta))
    def body(ps,c):
        for a,b in zip(ps,ps[1:]+ps[:1]):
            d.poly([P(*a,-36),P(*a,36),P(*b,36),P(*b,-36)],c)
        for z in [-36,36]:
            d.poly([P(*v,z) for v in ps],c)
    body([(-112,-46),(-70,-88),(20,-88),(65,-50),(112,-40),(115,-14),(-112,-14)],color)
    z=36 if cos(turn)>0 else -36
    for pane in [[(-85,-52),(-59,-80),(-23,-80),(-23,-52)],[(-15,-80),(15,-80),(50,-52),(-15,-52)]]:
        d.poly([P(*v,z) for v in pane],dark)
    d.l(*P(-96,-39,z),*P(102,-36,z),A,7*s)
    for X in (-70,72):
        m,n=P(X,-19,z)
        d.dot(m,n,22*s,'071220')
        d.dot(m,n,13*s,light)
        d.dot(m+6*s*cos(travel/21),n+6*s*sin(travel/21),4*s,dark)
    d.l(*P(100,-34,z),*P(112,-34,z),W,11*s)
    d.glow(*P(112,-34,z),33*s,24*s,A,.32)

def garage(d,x,y,w):
    d.rect(x+w*.5,y+9,w,18,steel)
    d.rect(x+w-11,(y+1220)/2,22,1220-y,dark)
    d.box(x+w/2,y-118,w,232,'112F3F')
    d.path([(x,y-149),(x+w/2,y-227),(x+w,y-149),(x+w,y)],C,14)
    d.rect(x+w*.5,y-143,w,9,steel)
    for j in range(4):
        d.rect(x+w/2,y-50-j*19,w-26,6,dark)
    d.tag('P',x+w/2,y-183,40,C)
def deck(d):
    d.box(526,1233,895,26,steel)
    d.l(100,1222,949,1222,W,3)

def hill(d):
    deck(d)
    garage(d,690,956,232)
    b=go(d,'Bắc dốc',.28,.5)
    extra=go(d,'nối thêm',.46,1.7)
    x=mix(457,111,extra)
    start=go(d,'Dốc ngắn',.32,1.8)
    a=sm(b,.1,.9)
    f=.21+.22*start-.25*extra+.55*go(d,'Nhẹ tay',.58,2.2)
    h=atan2(-264,690-x)
    d.path([(x,1226),(690,962)],'CE8855',22,b)
    d.l(x,1220,690,956,'FFE5AB',8,b)
    pts=[(x,1220),(690,956)]
    X,Y=along(pts,f)
    car(d,mix(210+360*sm(d.u,.03,.24),X,a),mix(1220,Y,a),.78,h*a,0,X)
    d.arrow(X-115*cos(h)-80,Y-119*sin(h)-115,X-45*cos(h)-80,Y-45*sin(h)-115,A,15-8*extra,b)
    d.tag('Dốc ngắn' if extra<.55 else 'Dốc dài, tốn chỗ',487,1356,39,A,b)

def paper(d):
    # Trải tam giác rồi đưa điểm tiếp xúc chạy dọc giấy, nét đỏ lên đúng một vòng.
    redline=go(d,'tô đỏ',.12,1.35)
    wrap=go(d,'quấn quanh',.24,4.65)
    roll=go(d,'Quấn tiếp',.64,3.1)
    x=194+316*wrap
    y=1148
    r=92
    d.rect(x,954,2*r,678,'B97A38')
    d.rect(x-23,954,99,678,'E9AB4E')
    d.rect(x-58,954,19,678,A)
    d.rect(x,650,2*r,61,steel)
    d.l(x-r,681,x+r,681,light,5)
    def paperpoint(u):
        turn=(min(u,wrap)-wrap)*2*pi
        return x+r*sin(turn)+r*2*pi*max(0,u-wrap),y-155*u+16*cos(turn)
    for j in range(60):
        a,b=j/60,(j+1)/60
        p,q=paperpoint(a),paperpoint(b)
        d.poly([p,q,(q[0],q[1]+155*b),(p[0],p[1]+155*a)],'FAF1D9',.94 if cos(2*pi*(min(a,wrap)-wrap))>=0 else .15)
    for j in range(60):
        a,b=j/60,(j+1)/60
        if a<=redline:
            d.l(*paperpoint(a),*paperpoint(b),red,13,1 if cos(2*pi*(min(a,wrap)-wrap))>=0 else .25)
    for j in range(120):
        if j>=120*roll:break
        a=j/60
        P=lambda u:(x+r*sin(u*2*pi),y-155*(1+u)+16*cos(u*2*pi))
        d.l(*P(a),*P(a+1/60),red,13,1 if cos(2*pi*a)>0 else .26)
    d.dot(*paperpoint(0),11,W,.3 if cos(2*pi*wrap)<0 else 1)
    d.dot(*paperpoint(1),11,A,redline)
    d.arrow(x+136,y+16,x+136,y-139,A,7,sm(wrap,.8,1))
    d.tag('Cao hơn',x+245,y-60,31,A,sm(wrap,.8,1))
    d.tag('Một vòng quanh bút',510,1374,38,W,sm(wrap,.78,1))

def screw(d,x,top,base,p,rev=0,r=41,tint=light,length=1):
    d.rect(x,(top+base)/2,r*1.54,base-top,steel)
    d.rect(x+r*.4,(top+base)/2,r*.64,base-top,'496A7B')
    d.rect(x-r*.45,(top+base)/2,r*.19,base-top,'D4E5E6')
    for j in range(-1,int((base-top)/p)+3):
        y=base-(j+rev%1)*p
        if y<top-p or y>base+p:continue
        ps=[(x+r*sin(2*pi*u),y-p*u) for u in (i/24 for i in range(-6,7)) if top<=y-p*u<=base and base-y+p*u<=(base-top)*length]
        d.path(ps,dark,15)
        d.path([(X,Y-2) for X,Y in ps],tint,9)
    d.orbit(x,top,r*.83,r*.22,steel,1,8)

def nut(d,x,y,a=1,rot=0,wide=1,cut=0):
    for j in range(6):
        t=rot+j*pi/3
        if cos(t+pi/6)<=0:continue
        X=lambda t:x+wide*105*sin(t)
        l,h=X(t),X(t+pi/3)
        d.rect((l+h)/2,y,abs(h-l),64,('BA792F','E5A141','FFD077')[j%3],a*(1-.87*cut))
        d.l(l,y-32,h,y-32,'FFE0A1',6,a)
    for s in (-1,1):
        d.box(x+s*78*wide,y,32*wide,64,A,a*cut,5)
        for k in [-15,14]:d.l(x+s*71*wide,y+k-6,x+s*47*wide,y+k+3,A,11,a*cut)
    d.dot(x+wide*94*sin(rot),y,9,red,a*sm(cos(rot),0,.3)*(1-cut))

def assembly(d):
    if d.k==3:
        f=go(d,'trục có gờ',.10,3)
        support=go(d,'trong đế',.34)
        x=450-110*support
        rev=go(d,'chỉ được quay',.44,4)*1.8
        screw(d,x,684,1230,90,rev,65,red if f<.94 else light,f)
        for y in (656,1249):
            d.box(x,y,336,32,steel,support)
            d.box(x,y,198,54,dark,support)
            d.l(x-73,y-12,x+73,y-12,C,5,support)
        a=go(d,'một món',.79,.65)
        m=710
        d.poly([(m+142*cos(j*pi/3),949+106*sin(j*pi/3)) for j in range(6)],'9C6926',a)
        d.poly([(m+142*cos(j*pi/3),884+106*sin(j*pi/3)) for j in range(6)],A,a)
        d.orbit(m,884,70,47,dark,a,42)
        d.rect(m,884,98,65,dark,a)
        for j in range(3):
            d.l(m-48,885-13*j,m+43,903-13*j,steel,7,a)
        d.tag('Đai ốc',m,1116,41,A,a)
        d.tag('Trục chỉ quay',x,1363,38,C,support)
        return
    lower=go(d,'Vặn nó',.25,1.88)
    stage=go(d,'mặt sàn nhỏ',.33,.93)
    rev=go(d,'mình quay trục',.42,d.end*.5)*2
    turn=2*pi*rev
    x=486
    y=838+224*lower
    screw(d,x,658,1220,112,rev,55)
    nut(d,x,y,1,turn-4*pi*lower,1.27,1-lower)
    d.tag('Rãnh ôm lấy ren',x,1340,42,A,1-lower)
    d.arrow(198,y+80,x-102,y+14,A,9,1-lower)
    if stage>.001:
        Y=y-50
        top=lambda u,v:(x+stage*(u*cos(turn)-v*sin(turn)),Y+.23*stage*(u*sin(turn)+v*cos(turn)))
        corners=[top(u,v) for u,v in [(-222,-68),(222,-68),(222,220),(-222,220)]]
        for p,q in zip(corners,corners[1:]+corners[:1]):d.l(*p,*q,dark,32)
        d.poly(corners,steel)
        car(d,*top(0,132),stage*1.1,0,turn)
        d.dot(*top(184,196),9,A)
        d.orbit(x,1037,325,102,R,.72,4)
        d.arrow(x+335,1023,x+294,1083,R,9)
        d.l(147,y,235,y,R,6)
        d.tag('Cùng quay, sàn vẫn ở độ cao cũ',516,1340,38,R,sm(rev,0,.54))

def hoist(d):
    k=d.k
    x=384 if k==8 else 488
    p=78
    crank=0
    ride=0
    rails=1
    marker=0
    if k==5:
        rails=go(d,'Hai bên sàn',.19,2)
        rev=go(d,'xoay cái vít',.67,3.4)*2
        jam=go(d,'muốn quay',.44,.8)*(1-go(d,'chặn lại',.58,.52))
    elif k==6:
        marker=go(d,'giọt sơn',.01,.62)
        fine=go(d,'Ren càng sít',.56,.7)
        p=mix(112,51,fine)
        rev=go(d,'Quay đúng',.13,2.1)*(1-fine)+go(d,'mỗi vòng',.7,1.9)
    elif k==7:
        crank=go(d,'tay quay dài',.055,1)
        rev=go(d,'Bàn tay',.15,4.1)+go(d,'Đổi quãng đường',.49,4)
    else:
        crank=1
        rev=1.48+1.52*sm(d.t,0,1.49)-3*go(d,'chiều ngược lại',.27,3.5)
        ride=go(d,'đẩy chiếc xe',.11,1.38)
        garage(d,613,866,306)
    angle=2*pi*rev
    y=1100-p*rev
    deck(d)
    for side in [-1,1]:
        X=x+side*202
        d.box(X,983,46,470,steel,rails)
        d.box(X,983,24,459,dark,rails)
        d.path([(X-21,754),(X-21,1202)],light,4,rails)
    tint=A if k==8 and d.u>.74 else light
    screw(d,x,686,1206,p,rev,46,tint)
    d.box(x,1204,221,31,dark)
    d.orbit(x,684,51,20,steel,1,11)
    d.l(x-37,684,x+37,684,steel,35)
    if k==6:
        d.dot(x+36*cos(angle),684+15*sin(angle),11,red,marker)
        # Vạch góc trên hình chiếu bằng, cùng góc với chấm trên đầu trục.
        d.dot(764,705,82,dark)
        d.dot(764,705,67,steel)
        d.orbit(764,705,51,51,light,.6,2)
        d.dot(764+51*cos(angle),705+51*sin(angle),12,red,marker)
        d.l(837,705,859,705,W,5)
        d.tag('Nhìn từ trên',766,590,28,W)
    if crank>.001:
        h=x+251*crank*cos(angle)
        v=680+65*crank*sin(angle)
        d.orbit(x,680,251,65,A,.52*crank,4)
        d.l(x,680,h,v,'A6682B',24)
        d.l(x,674,h,v-6,A,15)
        d.l(h,v-9,h,v-80,red,28)
        d.ball(h,v-80,20,red)
        if k==7:
            d.glow(h,v-59,71,76,A,.32)
            d.l(h+67,v-98,h+27,v-69,'D19168',36,crank)
            for j in range(3):d.l(h+21,v-77+16*j,h-11,v-67+16*j,'F1BE93',15,crank)
            d.arrow(h-47*sin(angle),v-72+16*cos(angle),h-111*sin(angle),v-72+61*cos(angle),C,8,sm(rev,.04,.3))
    nut(d,x,y+61,1,0,1.05)
    d.rect(x,y+30,164,19,'DA8E36')
    for s in (-1,1):
        X=x+202*s
        d.l(x+s*147,y+21,X,y+21,A,18,rails)
        d.box(X,y+21,22,47,A,rails)
        d.dot(X,y+21,7,dark,rails)
        if k==5:
            d.orbit(X,y+21,45,45,R,jam,9)
    d.box(x,y+14,352,28,steel)
    d.l(x-161,y,x+161,y,W,4)
    car(d,x+391*ride,mix(y,866,ride)-7,1.07,travel=391*ride)
    if k==5:
        d.tag('Tai trượt giữ hướng xe',510,1345,41,C,rails)
        d.arrow(797,1119,797,870,C,9,rails)
        d.arrow(x+149,y-76,x+198,y-11,A,7,rails)
        d.arrow(x-149,y-76,x-198,y-11,A,7,rails)
    elif k==6:
        Y=1100-p
        for h in [Y,1100]:
            d.l(690,h,880,h,W,3)
        d.arrow(800,1098,800,Y+2,A,8,marker)
        d.l(x+52,1206-p,x+95,1206-p,C,4)
        d.tag('Một vòng',331,1341,38,W)
        d.tag('Một bước ren',674,1341,38,A)
        d.tag('=',487,1341,38,steel)
        d.tag('Vít một đường xoắn',505,1410,29,steel)
    elif k==7:
        loss=go(d,'Ma sát',.8,.68)
        d.arrow(795,1110,795,y-4,C,8)
        d.glow(x,y+71,122,91,red,.51*loss)
        d.tag('Tay đi xa, sàn nhích lên',506,1343,42,A,1-loss)
        d.tag('Ma sát trong ren',508,1343,42,R,loss)
    else:
        nextcar=go(d,'chiếc tiếp theo',.5,2.4)
        if nextcar>.001:car(d,x-451*(1-nextcar),y-9,.93,travel=451*nextcar,color=C)
        d.tag('Con dốc quấn quanh trục',506,1340,40,A,go(d,'con dốc dài',.74,.58))

def draw(d):
    if d.k==1:hill(d)
    elif d.k==2:paper(d)
    elif d.k<=4:assembly(d)
    else:hoist(d)
