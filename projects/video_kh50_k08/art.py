"""Pineapple, three controls and the reversible geometry of a cooling gel."""
from math import *
from core.minh_hoa import sm,mix,A,C,R,G,B,W
from core.visual import vector_layer, stamp
THEME=('FFC960','152437')
ACCENTS={1:['ống hút'],2:['chia đều'],3:['dứa tươi'],4:['protein'],5:['mạng lưới'],6:['bromelain'],7:['đổi hình dạng'],8:['rong biển']}
def dish(v):
    v.oval('5C7C8C/93C1D8',0,10,187,48)
    v.oval('E0F8FA/8FB0C6/E6F6F7',0,0,194,45)
    v.oval('7FA1AB/B1DBE4',0,-3,151,31)
    v.oval('163547',0,3,118,26,.6)
def ring(v):
    v.oval('DD752E',0,5,97,31)
    v.oval('FFE17D/FFC337/EE8729',0,0,97,31)
    for i in range(23):
        r=tau*i/23
        v.line('FFE99D',4,(37*cos(r),11*sin(r)),(88*cos(r),28*sin(r)),a=.67)
    v.oval('C66320',0,0,26,10)
    v.oval('FAB538',0,4,23,7)
def jelly(v,agar=False):
    v.shape('C6FFF1/58C2BC/1D696C' if agar else 'FFEAC5/FFB82E/C76733',(-89,-157),(89,-157),(122,-12),(121,27,-121,27,-122,-12))
    for i in range(-3,4):
        v.line('FFFFD0',9,(i*22,-153),(i*30,-7),a=.34)
    v.oval('DFFFF3' if agar else 'FFF0AC',0,-157,89,24)
    stamp(v,ring,0,-162,.80)
    for j in range(16):
        v.oval('FFF7CD',82*sin(j*4),-40-(j*17)%84,2+j%3,a=.62)
def glass(v):
    v.shape('AFDFE8/467292/8DA6AE',(-114,-285),(-106,-20),(-106,18,106,18,106,-20),(114,-285),a=.37)
    v.oval('578899/8EC6DB',0,-285,114,20,.6)
    v.oval('254256',0,-287,104,15)
def rim(v):
    v.line('E4F7FF',4,(-114,-285),(-106,-20),(-106,18,106,18,106,-20),(114,-285),a=.85)
    v.line('FFFCE6',11,(-91,-264),(-85,-40),a=.51)
    v.line('F3F8EA',3,(90,-137),(88,-51),a=.8)
    v.oval('E6F7FF',0,-285,116,4,.65)
    v.oval('D2F3FA',0,-11,102,6,.23)
def cup(v,x,y,s,fill=1,r=0,wet=False,water=False,fruit=False):
    with v.group(x,y,r,s):
        stamp(v,glass,0,0)
        if fill>.01:
            top=-31-173*fill
            h=100*tan(r) if wet else 0
            v.shape('E9F8FF/98DCE5/4486A7' if water else 'FFF5B3/EDAC39/DC7725',(-100,top+h),(100,top-h),(97,-21),(60,-4,-60,-4,-97,-21))
            with v.group(0,top,-r if wet else 0):
                v.oval('E6FCFF' if water else 'FFF5AA',0,0,99/cos(r) if wet else 99,14)
                if fruit:stamp(v,ring,0,0,.83)
            for n in range(12):
                v.oval('FFFFED',78*sin(n*2.19),-27-((n*37)%137)*fill,2+n%3,a=.45)
        stamp(v,rim,0,0)
def pineapple(v):
    for i in range(-3,4):
        with v.group(0,-78,i*.29):
            v.shape('CBEA73/447E45/244048',(-21,6),(-36,-50,0,-128+abs(i)*11),(39,-50,21,7))
            v.line('E1F6A4',2,(0,-11),(0,-95+abs(i)*9),a=.52)
    v.oval('FFD468/EB9328/713A22',0,0,78,108)
    for j in range(-3,4):
        for i in range(-2,3):
            x,y=i*29+((j%2)*14),j*26
            if (x/65)**2+(y/96)**2>1:continue
            v.shape('FFED85/D68E29/A66128',(x-14,y),(x,y-16),(x+14,y),(x,y+16))
            v.oval('8A4920',x,y,3)
def enzyme(d,x,y,phase=0,s=1):
    with vector_layer(d.img) as v:
        with v.group(x,y,s=s):
            for i in range(8):
                a=i*.68-.76
                v.oval('FFDE96/FB8069/B92D52',47*cos(a)-12,46*sin(a)+phase*sin(i*4)*29,27+4*sin(i),23)
            v.oval('F19461/DB434C',-15,-3,31)
            v.oval('FFE9B4',-30,-13,8)
def scaffold(d,cut=0,net=1,dissolve=0):
    for m in range(6):
        for j in range(9):
            x=163+j*91+23*sin(m+j+d.t*.41)
            y=697+m*120+29*cos(3*j+m*.7+d.t*.5)
            d.dot(x,y,6+j%3,'82B9F2',.54)
    for m in range(5):
        for j in range(6):
            f=sm(cut,j*.10,j*.10+.37)
            x=149+j*128
            pts=[]
            for i in range(7):
                n=j+i/6
                z=(1-net)*36*sin(m+j+d.t*.55)
                pts.append((x+128*i/6+f*(12-24*i/6+8*sin(m+j+d.t)),760+126*m+36*sin(n*pi*.98+m*.85+d.t*.5)+z+f*(32*sin(m*3+j*5)+16*cos(i*.65+j))))
            d.path(pts,'1B4867',21,.8)
            d.path(pts,C if m%2 else A,12)
            for q in pts[::3]:d.ball(*q,9,W if m%2 else 'FFE58A')
            if m<4 and j%2==m%2 and net*(1-f)>.001:
                xx,yy=pts[0]
                yy2=760+126*(m+1)+36*sin(j*pi*.98+(m+1)*.85+d.t*.5)
                d.l(xx,yy,xx,yy2,'E2F7E2',8,net*(1-f))
                d.ball(xx,yy,14,'F2F7CF',net*(1-f))
def draw(d):
    k,u,t=d.k,d.u,d.t
    if k in (1,8):
        change=sm(u,.43,.58) if k==8 else 0
        d.glow(270,1070,480,605,A,.13)
        with vector_layer(d.img) as v:
            stamp(v,dish,302,1210,1.18)
            lift=sm(u,.18,.42) if k==1 else 1
            melt=sm(u,.76,.92) if k==8 else 0
            if melt>.02:v.oval('FFC74C/E27B1F',0+302,1195,202*melt,40*melt)
            stamp(v,jelly,302,1200,1.37,sy=1.37*(1+.04*sin(t*7)*sin(lift*pi))*(1-.90*melt))
            if lift<1:
                stamp(v,rim,302,925-lift*154,1.05,pi,a=1-lift)
            stamp(v,dish,768,1210,1.14)
            if k==1:
                cup(v,768,1202,1.21,wet=True,fruit=True)
                f=sm(u,.62,.81)
                if f>0:
                    with v.group(790,1077-200*(1-f),.21):
                        v.line('F8EFE0',17,(0,0),(0,-330),(70,-380),a=f)
                        for j in range(9):v.line('D44849',17,(0,-j*36),(0,-j*36-18),a=f)
            else:
                stamp(v,jelly,768,1200,1.37,args=(True,),a=change)
                stamp(v,pineapple,769,1041,1.03,a=1-change)
            if k==1:stamp(v,pineapple,537,749,.70,r=.14*sin(t*.8))
        d.tag('Gelatin' if k==8 else 'Dứa đóng hộp',302,1360,40,A)
        d.tag('Rau câu' if k==8 else 'Dứa tươi',768,1360,40,C,change if k==8 else 1)
        if k==8:
            a=sm(u,.55,.69)
            for j in range(2):
                x=302+j*466; clr=C if j else A
                for h in range(3):
                    y=671+h*61
                    gap=0 if j else 26*sm(u,.75,.9)
                    d.l(x-136,y,x-gap,y,clr,11,a)
                    d.l(x+gap,y,x+136,y,clr,11,a)
                    for off in (-91,91):
                        d.ball(x+off,y,10,clr,a)
                        if h<2:d.l(x+off,y,x+off,y+61,clr,7,a)
            if a>0:enzyme(d,317+449*sm(u,.72,.89),729,0,.79*a)
    elif k in (2,3):
        rot=0 if k==2 else .26*sm(u,.39,.57)-.45*sm(u,.68,.89)
        q=sm(u,.18,.42)
        with vector_layer(d.img) as v:
            if k==2:
                with v.group(535,745,s=1.03-.12*q):
                    v.shape('DBE9EA/7EA1B0/3E637C',(-235,-45),(235,-45),(165,115,-165,115,-235,-45))
                    v.oval('F9FFFF',0,-45,235,47)
                    v.oval('AFDAEE',0,-42,222,38)
                    v.line('F7FAE8',17,(119*sin(2*t),-42),(143*sin(2*t)+82,-164))
            else:
                for j in range(5):
                    x=181+182*j;y=700+18*cos(j+t)
                    for b in range(3):
                        a=b*pi/3+t*.08
                        v.line('A3E9FF',6,(x-34*cos(a),y-34*sin(a)),(x+34*cos(a),y+34*sin(a)),a=.72)
            with v.group(540,1200,rot):
                v.rect('A9D5DB/557184/405068',-462,0,924,34)
                v.rect('C9EFF4',-462,0,924,5)
                for j in range(3):
                    ext=1 if k==3 else sm(u,[.82,.45,.61][j],[.96,.58,.77][j])
                    cup(v,(j-1)*298,-7,1.04,.69*q+.31*ext if k==2 else 1,wet=j==1,water=j==0 or ext<.03)
                    if k==2 and .02<ext<.98:
                        xx=(j-1)*298
                        v.oval('9DE7FF' if j==0 else 'FFDA51',xx,-498+((t*3)%1)*270,13,21)
        for j,s in enumerate(['Nước lọc','Dứa tươi','Dứa đun']):
            d.tag(s,540+(j-1)*298,1413,37,[W,A,C][j],1 if k==3 else sm(u,.3+.12*j,.4+.12*j))
        if k==3:
            y=1200-219*cos(rot)
            d.l(382,y,803,y,W,3,sm(u,.63,.85))
    elif k==4:
        f=sm(u,.12,.42)
        with vector_layer(d.img) as v:cup(v,540,1352+f*103,2.15+f*.78,water=True)
        if f>.28:
            d.box(540,1028,900,812,'14324C',f*.93,r=60)
            scaffold(d,net=sm(u,.71,.94))
            d.tag('Nước',540,1410,38,B,f*(1-sm(u,.42,.52)))
            d.tag('Chuỗi gelatin',540,1410,39,A,sm(u,.47,.56))
    elif k in (5,6):
        cut=sm(u,.57,.88) if k==5 else sm(u,.31,.73)
        scaffold(d,cut,sm(u,0,.37) if k==5 else 0)
        if k==5:
            x,y=160+753*cut,979
            if 0<cut<1:
                for j in [-1,1]:
                    b=j*(.32+.22*cos(t*11))
                    d.l(x-90*cos(b),y-90*sin(b),x+99*cos(b),y+99*sin(b),W,12)
                    d.dot(x-95*cos(b),y-95*sin(b),22,R,1,11)
                d.ball(x,y,13,A)
            d.tag('Cùng lượng protein',540,1408,38,A,sm(u,.72,.84))
        else:
            with vector_layer(d.img) as v:stamp(v,pineapple,228,659,.47,a=1-sm(u,.11,.25))
            for j in range(3):enzyme(d,207+650*cut,758+j*248+30*sin(t+j),0,.76)
            d.tag('Bromelain',540,601,46,R,sm(u,.2,.29))
            d.tag('Đoạn ngắn',540,1410,40,A,sm(u,.64,.82))
    else:
        a=1-sm(u,.20,.30)
        if a>0:
            d.box(540,967,922,633,'D9EBCD',r=16)
            d.photo('dua','Shixart1985 · CC BY 2.0',540,967,898,611,1,.008)
        if a<1:
            if a>0:d.rect(540,974,990,741,d.base,1-a)
            boil=sm(u,.32,.42)*(1-sm(u,.47,.59))
            hot=sm(u,.49,.69)
            with vector_layer(d.img) as v:
                for x in (308,765):
                    cup(v,x,1300,1.23,.97 if x==308 else .97-.16*boil,fruit=True)
                for j in range(6):
                    x=767+22*(j-2.5)
                    v.oval('F8D663/F85036',x,1336-7*sin(7*t+j),16,35,boil)
                    v.oval('FFF6D6',x,912-(t*175+45*j)%163,10,14,boil*.87)
            enzyme(d,301,762,0,1.3)
            enzyme(d,775,762,hot,1.3)
            d.tag('Tươi',308,1428,40,A)
            d.tag('Qua nhiệt',765,1428,40,C,sm(u,.3,.38))
