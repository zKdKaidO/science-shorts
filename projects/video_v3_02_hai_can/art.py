"""Hai phép cân. Kích thước tính trong hệ tọa độ cục bộ của cốc."""
from math import sin,cos,pi,exp
from core.minh_hoa import sm, mix, W
from core.visual import vector_layer, stamp

THEME='4CD6E9','0B1729'
INK='FFCC68'
SEA='54F4E4'
CORAL='FF806A'
DARK='0B1831'
BRASS='FFD378'
SFX=[dict(khung=k,t_hh=t,am=name,muc=-34,ly_do=why) for k,t,name,why in [
    (1,7.79,'glass_ping','Cốc vừa đặt lên mặt cân'),(1,9.38,'click','Chỉnh cân về không'),
    (4,.74,'tick','Mở số của cân dưới'),(8,13.48,'click','Đối chiếu hai giá trị')]]

def rr(p,c,x,y,w,h,r,a=1,k=0):
    p.shape(c,(x+r,y),(x+w-r,y),(x+w,y,x+w,y+r),(x+w,y+h-r),(x+w,y+h,x+w-r,y+h),
            (x+r,y+h),(x,y+h,x,y+h-r),(x,y+r),(x,y,x+r,y),a=a,k=k)

def electronic(p):
    for i in (-1,1):
        rr(p,'10192D',i*211-40,122,80,26,9)
    rr(p,'DFEAF0/8297AA/3E5065',-311,-5,622,140,39)
    rr(p,'57708A/223B54/15283D',-309,6,618,121,35)
    rr(p,'1C2B42',-267,-20,534,32,12)
    rr(p,'90A2BA/F3FDFF/92B2C1',-275,-36,550,33,15,k=1)
    rr(p,'BACDD9',-165,14,330,103,18)
    rr(p,'0D2A31/132036',-161,18,322,95,15)
    p.line('308981',2,(-142,105),(142,105))
    for i in (-1,1):
        x=235*i
        p.oval('101E30',x,70,34)
        p.oval('779CB1/20364B',x,66,31)
        p.oval('2A475C',x,67,28)
        if i<0:
            p.oval('97E9D0',x,66,13)
            p.oval('2A475C',x,66,10)
            p.line('2A475C',10,(x,47),(x,59));p.line('97E9D0',4,(x,51),(x,65))
        else:
            p.line('ABD7DF',4,(x-12,57),(x+12,57));p.line('ABD7DF',4,(x,57),(x,78))

def jar(p):
    p.shape('B8F6FF/337193/AEDEED',(-231,-372),(-207,-5),(-195,20,195,20,207,-5),(231,-372),
            (150,-351,-150,-351,-231,-372),a=.23,k=1)
    p.oval('618695/214159',0,-373,233,22)
    p.oval('13263B',0,-374,224,16)
    p.oval('B3E2EA',0,-8,208,19,.72)
    p.oval('367294',0,-14,201,14)

def glass(p):
    for i in [-1,1]:
        p.line('C3F1FA',5,(i*231,-371),(i*207,-5),a=.87)
        p.line('F1FFFF',4,(i*206,-5),(i*189,5),a=.67)
        p.shape('F8FFFF/CAF7FF',(i*218,-356),(i*201,-61),(i*182,-54),(i*194,-356),a=.32,k=1)
        p.line('F0FFFF',6,(i*210,-336),(i*204,-244),a=.72)
    p.line('E2FAFF',5,(-231,-372),(-194,-343,195,-343,231,-372))
    p.line('DAFDFA',3,(-231,-372),(-194,-400,195,-400,231,-372),a=.75)
    p.line('B7ECF7',4,(-207,-6),(-185,16,185,16,207,-6),a=.82)
    for j in range(16):
        y=-47-j*18
        p.line('EAFAFF',3,(122+(j%4!=0)*22,y),(168,y),a=.72)

def finger(p):
    # The free end is the index fingertip. The other fingers curl under the palm.
    p.shape('95533C/CC7657/EE9B77',(60,-224),(95,-151),(137,-131),(161,-118,179,-137,178,-154),
            (181,-184),(212,-179,229,-189,224,-214),(221,-282),(87,-302))
    p.shape('F8C4A2/E7976F/B9604A',(102,-266),(135,-169),(151,-141,191,-141,193,-171),
            (187,-226),(205,-204),(228,-176,262,-196,250,-230),(233,-312))
    p.line('934333',4,(181,-177),(164,-220),(141,-230),a=.6)
    p.shape('E68D6D/FAC5A1/ECA17A',(-42,-34),(-44,-151),(-49,-253,-51,-286,17,-322),
            (110,-372),(159,-399,214,-394,281,-391),(357,-446),(446,-328),(331,-264),
            (268,-230,213,-244,150,-261),(111,-255,78,-242,54,-229),(46,-169),(42,-36),
            (41,14,-38,14,-42,-34),k=1)
    p.line('F9D2BB',6,(-35,-124),(-36,-236,-42,-276,14,-306),a=.8)
    rr(p,'EB9F8C/FFD3C3/FFF3E2',-32,-72,58,58,19,.9)
    p.line('B86851',3,(-25,-108),(0,-118,22,-107),a=.52)
    p.line('BF694E',2,(-17,-100),(6,-107,18,-101),a=.52)
    p.line('B56849',4,(43,-223),(63,-267,129,-274),a=.62)
    p.shape('D27557/F0A684/FCC098',(143,-269),(60,-235),(27,-213,51,-173,84,-184),
           (176,-215),(235,-217,243,-254,202,-271))
    p.line('B2684F',3,(53,-184),(71,-170,114,-199,171,-213))
    p.shape('127D87/234B74',(262,-401),(460,-524),(523,-363),(354,-250))
    p.line('96E5D8',13,(278,-402),(360,-265))

def block(p,blue=False):
    colors=('405262/DBF5FF/5987A9','24486D','E4F7FF') if blue else ('BB612D/FFCA78/D18339','9D4E2B','FFDD98')
    rr(p,colors[0],-67,-56,134,118,6,k=1)
    p.shape(colors[1],(46,-45),(66,-54),(66,57),(46,62))
    p.shape(colors[2],(-66,-52),(-46,-65),(63,-65),(66,-54),(45,-44),(-66,-44))
    for y in range(-24,48,11):
        p.line('FFFFFF',1.6,(-58,y),(34,y-4),a=.23)
    p.line('FFFFFF',3,(-59,-40),(-59,56),a=.54)
    p.oval('57483B',0,-63,14,14);p.oval(colors[2],0,-63,8)

def stand(p):
    rr(p,'536C85/92ABB7/3B516C',-368,-748,24,902,11,k=1)
    rr(p,'C4D7DE/586D88',-372,-754,393,19,8)
    rr(p,'ADC3C8/263C51',-421,130,130,27,11)
    for y in (-742,-65):
        rr(p,'587385/24394E',-389,y-20,66,42,10)
        p.oval('9EBABE',-356,y,9);p.oval('1A3445',-356,y,4)
    p.rect('DCE6EB',-4,-740,8,47)
    rr(p,'C7D8E1/92AAB6/4A6988',-131,-706,262,110,25)
    rr(p,'152636',-110,-690,220,77,14)
    p.line('DCE6EB',7,(0,-598),(0,-579))

def water(p,y,front,wave,t):
    r=197-y*.065
    if not front:
        p.shape('2EACCC/1A79AA/14517C',(-r,y),(-196,-16),(-152,5,152,5,196,-16),(r,y),a=.94)
        p.oval('6CF1F4/2191B9',0,y,r,17)
        for j in range(10):
            yy=-38+(y+57)*((j*.279+t*.045)%1)
            p.oval('AFF4FF',168*cos(5*j),yy,2+j%3,a=.45)
    else:
        p.shape('75ECF0/0086B2/1B679A',(-r,y),(-196,-16),(-152,5,152,5,196,-16),(r,y),(106,y+22,-106,y+22,-r,y),a=.31)
        p.line('A2FFFF',3,(-r,y),(-138,y+22+wave,113,y+22-wave,r,y))
        if abs(wave)>.05:
            p.line('D1F9FF',3,(-136,y+10),(0,y+30+wave,145,y+8),a=.48)
    p.oval('AAFFFF',0,-14,191,8,.18)

def apparatus(d,x,base,s=1,n=0,fing=False,depth=0,b=0,reading=None,top=False,hide=False,sw=0,blue=False,highlight=0):
    t=d.t
    height=-242-depth*19+sw*.16
    with vector_layer(d.img) as p:
        with p.group(x,base,s=s):
            p.oval('050C1E',0,142,420,59,.68,k=3)
            if top:stamp(p,stand,0,0)
            stamp(p,electronic,0,0)
            if d.k==8:
                rr(p,'8BA7BF/364762',-85,-599,170,24,10)
            with p.group(y=-50-(48*sin(pi*sm(t,6.45,7.78)) if d.k==1 else 0)):
                stamp(p,jar,0,0)
                water(p,height,False,0,t)
                if fing:
                    enter=sm(t,10.88,11.91) if d.k==1 else 1
                    stamp(p,finger,650*(1-enter),b-45*(1-enter),a=enter)
                else:
                    p.line('E7F7F8',3,(0,-529 if top else -527),(0,b-61))
                    stamp(p,block,0,b,args=(blue,))
                water(p,height,True,sw,t)
                if highlight>0:
                    if fing:
                        rr(p,'A4FFF3',-42,height+3,84,max(6,b-height),30,.7*highlight)
                    else:
                        rr(p,'74FFF3',-67,b-56,134,118,6,.85*highlight)
                stamp(p,glass,0,0)
    display='?' if hide else str(n)+' g'
    d.tag(display,x,base+65*s,59*s,SEA)
    if top:d.tag(str(reading)+' g',x,base-654*s,47*s,BRASS)

def bag(d,t,reverse=False):
    support=sm(t,7.95,9.75) if not reverse else 1.
    x=516;y=1050-17*support+5*sin(t*2)
    with vector_layer(d.img) as p:
        with p.group(x,y):
            p.oval('090F22',0,378,375,82,.74,k=3)
            # Carrying handle with a pressure crease at the hook.
            p.line('AF613A',21,(-128,-118),(-123,-385,116,-385,134,-118))
            p.shape('CE7D47/F6B25F',(-199,-159),(198,-159),(175,191),(-170,191))
            p.shape('AA5937/CF773C',(149,-155),(205,-183),(208,155),(174,191))
            p.line('FFE1A4',7,(-195,-155),(148,-155),(204,-182))
            p.line('C9743C',3,(138,-135),(143,178))
            p.line('945032',13,(-94,-136),(-82,-11,83,-11,96,-136))
            for j in (-1,1):
                p.oval('633B34',j*94,-134,14)
                p.oval('FFE3A8',j*94,-134,7)
            # Wrist comes in from the right to hold the handle.
            p.shape('DF936A/FFD3AE',(387,-402),(143,-355),(9,-353),(-69,-351,-91,-317,-72,-282),
                    (-11,-244),(96,-251),(199,-277),(390,-282))
            for j in range(4):rr(p,'FFCCA9/DF8968',-78+j*41,-332+j*5,44,82-6*j,19)
            rr(p,'21687A/19516C',257,-408,291,154,18)
            with p.group(y=(1-support)*205):
                p.shape('EC9971/FCC9A5',(-438,227),(-290,223),(-215,174,-155,169,-107,190),(132,190),
                    (194,189,207,220,163,237),(5,284),(-117,305,-208,293,-289,309),(-433,335),a=support)
                rr(p,'347B98/234466',-489,196,194,160,12,support)
    d.arrow(x-3,y-340,x-3,y-505+85*support,BRASS,11)
    d.arrow(x+4,y+164,x+4,y+29,SEA,12,support)
    if reverse:d.arrow(x+67,y+200,x+67,y+324,CORAL,12,sm(t,6,7))

def force(d,reverse):
    t=d.t
    if reverse and 2.7<t<8.75:
        bag(d,t,True)
        return
    x,y=522,988
    with vector_layer(d.img) as p:
        rr(p,'2D8FB7/153659/0B2646',89,591,866,786,42)
        p.rect('59E7E8',94,630,855,5)
        for j in range(30):
            fy=696+((j*117-9*t)%615)
            p.oval('B9EAF2',131+(j*263)%782,fy,2+j%4,a=.17)
        p.line('D8E0E0',3,(x,528),(x,y-156))
        stamp(p,block,x,y,2.37)
        for j in range(18):
            p.line('A4F7F6',3,(108,660+j*38),(144+18*(j%4==0),660+j*38),a=.45)
    if not reverse:
        up=sm(t,6.5,7.55);down=sm(t,4.55,5.55);end=sm(t,13.3,14.65)
        for i in range(-2,3):
            xx=x+i*57
            d.arrow(xx,728,xx,821,CORAL,8,down*(1-end),down)
            d.arrow(xx,1336,xx,1147,SEA,8,up*(1-end),up)
        d.tag("Mặt trên",x+230,800,33,CORAL,down*(1-end))
        d.tag("Mặt dưới",x+230,1170,33,SEA,up*(1-end))
        d.arrow(x,y+86,x,y-82,SEA,14,end,end)
        d.tag("Lực đẩy",x,748,42,SEA,end)
    else:
        d.arrow(x,y+67,x,y-104,SEA,14)
        d.tag("Nước đẩy vật",x,732,40,SEA)
        v=sm(t,11.75,12.8)
        d.arrow(x,y+155,x,y+326,CORAL,14,v,v)
        d.tag("Vật ép nước",x+187,1256,35,CORAL,v)
        if t>14.1:
            z=sm(t,14.1,15.25)
            d.box(x,1436,480,103,'233D52',z,28)
            d.tag("+20 g",x,1436,55,SEA,z)
            for i in (-1,1):
                d.arrow(x+135*i,1322,x+135*i,1389,CORAL,8,z,z)

def draw(d):
    k,t=d.k,d.t
    d.glow(484,985,850,760,'1C6796',.26)
    d.rect(540,1460,1100,270,'21475F',.3)
    d.l(0,1324,1080,1324,'6DBCCC',3,.15)
    for j in range(7): d.l(54+j*151,1327,7+j*170,1590,'5EACC6',2,.095)
    if k in (1,2):
        if k==1:
            b=-262+101*sm(t,11.38,12.94)
            depth=sm(t,11.83,12.94)*.53
            tare=sm(t,8,9.45)
            sw=10*sin(10*t)*exp(-max(0,t-12.3))*depth
        else:
            k2=sm(t,11,12.75)
            b=-161+67*k2
            depth=.53+.47*k2
            tare=1
            sw=9*sin(10*t)*((1-sm(t,4.8,8.5))*.77+sin(pi*k2))
        base=1205
        contact=1-sm(t,6.46,6.62)+sm(t,7.73,7.95)
        apparatus(d,497,base,1.04,n=round(12*depth+342*(1-tare)*contact),depth=depth,fing=True,b=b,sw=sw)
        if k==1:
            pulse=sm(t,2.2,2.7)*(1-sm(t,6.2,7))*(.75+.25*sin(6*t))
            d.arrow(167,1026,252,1026,CORAL,9,pulse)
            d.arrow(824,1040,739,1040,CORAL,9,pulse)
            d.tag("0 g",273,730,42,SEA,sin(pi*tare))
        else:
            u=sm(t,5.7,6.7)
            d.l(302,984,690,984,BRASS,3,u*.85)
            d.arrow(361,987,361,1051,BRASS,8,f=k2)
    elif k in (3,4):
        if k==4 and t>5.72:
            bag(d,t)
            return
        pct=sm(t,7.1,10.4) if k==3 else 1
        b=-413+262*pct
        sub=max(0,min(1,(b+242+60)/137))
        diff=round(sub*20)
        apparatus(d,542,1227,.91,n=diff,depth=sub,b=b,reading=100-diff,top=True,hide=k==3 or t<.72)
        if k==4:
            show=sm(t,.7,1.23)
            d.tag("−20 g",798,633,45,BRASS,show)
            d.tag("+20 g",800,1116,45,SEA,show)
            d.arrow(800,695,800,1050,SEA,6,show,sm(t,.94,2.6))
    elif k in (5,6):
        force(d,k==6)
    elif k==7:
        if t<13.8:
            phase=sm(t,.65,2.35)
            move=sm(t,5.3,6.5)
            x=489-124*move
            apparatus(d,x,1212,.94,n=round(6+6*phase),fing=True,depth=.53+.47*phase,b=-161+67*phase,highlight=sm(t,2.9,4.85))
            effect=sm(t,6.33,8.7)
            with vector_layer(d.img) as p:
                with p.group(x=x+390*effect,y=918-20*effect):
                    rr(p,'9FFFF8/28B3D0',-39,0,78,151,29,effect)
                    p.oval('CEFFFC',0,7,37,7,effect)
            d.tag('12 g',758,1102,43,SEA,sm(t,9.3,11))
        else:
            b=-190+74*sm(t,16.05,18.6)
            apparatus(d,520,1224,.87,n=20,depth=1,b=b,top=True,reading=80)
            d.arrow(663,1010,663,1076,BRASS,9,sm(t,15.95,16.4),sm(t,16,18))
    else:
        a=sm(t,4.25,6.18);b=sm(t,6.2,7.96);reveal=sm(t,13.4,14.6)
        for j,v in enumerate((a,b)):
            x=288+452*j
            col=BRASS if not j else '91D2FF'
            d.tag(('100 g','200 g')[j],x,639,49,col)
            immersion=max(0,min(1,(-111+257*v)/139))
            apparatus(d,x,1206,.646,n=20,depth=immersion,b=-413+257*v,
                      hide=not reveal,blue=j==1,highlight=sm(t,10.8,12.3)*(1-sm(t,14.3,16.2)))
            d.tag("20 cm³",x,820,39,W,sm(t,11,12.4))
        d.tag("=",515,1250,51,SEA,reveal)
