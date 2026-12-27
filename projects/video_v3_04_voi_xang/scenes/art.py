"""Cutaway of a mechanical fuel nozzle. The world keeps the same orientation in all cuts."""
from math import sin, cos, pi, atan2, sqrt
from functools import lru_cache
import numpy as np
from core.visual import vector_layer, stamp, dots, ease

# Satin metal, red enamel and amber fuel always share the same light source.
EDGE = '061923'
M = 'c5dfeb/657f91/183449'
CHROME = '5a788d/effeff/3a586e'
PALE = 'f8fcfb'
MID = '203d4d'
RED = 'ffb05d/f0442b/b81d1c'
AMBER = 'fff193/ffba26/ff641b'
TEAL = '69ffed'
PNEU = '159fb5'
ORANGE = 'ffad29'
WINE = '851831'

def ring(d,x,y,r,c,k=3,a=1):
    pts=tuple((x+r*cos(i*pi/18),y+r*sin(i*pi/18)) for i in range(37))
    d.line(c,k,*pts,a=a)

def bolt(d,x,y,r=10):
    d.oval('000b16',x,y+1,r*1.12)
    d.oval(CHROME,x,y,r,k=1)
    d.oval(M,x,y,r*.74)
    d.shape('173045',*((x+r*.5*cos(i*pi/3),y+r*.5*sin(i*pi/3)) for i in range(6)))

def casing(d,pts,c,w=4,line=EDGE):
    d.shape(c,*pts)
    d.line(line,w,*pts,pts[0])

def backdrop(d):
    d.rect('061620/0b2333/071723',0,0,1080,1920)
    d.oval('28617a',425,813,938,1070,.78,k=3)
    d.oval('149c9d',967,1100,750,850,.12,k=3)
    for x in range(0,1201,72):
        d.line('7db3bc',1.3,(x,0),(x,1920),a=.084)
    for y in range(0,1921,72):
        d.line('7db3bc',1.3,(0,y),(1080,y),a=.084)
    for x in range(0,1201,216):
        for y in range(0,1921,216):
            d.rect('a6cbcb',x-5,y-.8,10,1.6,.22)
            d.rect('a6cbcb',x-.8,y-5,1.6,10,.22)
    d.oval('051425',544,1256,527,137,.75,k=3)
    # Registration marks frame the object without becoming labels.
    for x,dir in ((46,1),(1034,-1)):
        for y,side in ((304,1),(1496,-1)):
            d.line('a1c2cf',2,(x+30*dir,y),(x,y),(x,y+34*side),a=.35)
        for i in range(56):
            d.line('a1c2cf',1.3,(x,342+20*i),(x+dir*(13 if i%5==0 else 5),342+20*i),a=.24)
    d.rect('cbdde1',0,0,1080,1920,.032,k=4)

def hose(d):
    # Protective grip and thick flexible feed hose.
    path=((908,344),(1018,402,1084,427,1095,563),(1100,722,1325,774,1532,756))
    for col,w,y in [(EDGE,76,0),('182f40',68,0),('2a4658',35,-6),('597284',6,-18)]:
        with d.group(0,y):
            d.line(col,w,*path)
    with d.group(861,313,r=.52):
        for i in range(7):
            d.rect(CHROME if i<3 else '1f3c4d/587084/0d2234',i*13,-49+i,12,98-2*i)
        d.rect('a4c4cb/233e50/617787',-6,-56,21,112)
        d.rect('ceedf7',-4,-43,16,3)
    grip=((724,105),(905,246),(920,257,921,278,911,294),(870,357),(858,372,843,374,822,367),
          (712,301),(693,282),(685,180))
    casing(d,grip,'456074/1d3344/071728',6)
    d.line('91adbc',5,(746,130),(892,247),(901,255,901,263,899,270))
    for j in range(8):
        with d.group(770+14*j,236+10*j,r=.64):
            d.rect('112334',-4,-51,8,106)
            d.rect('698598',-4,-47,2,93,.65)
    # Forged metal trigger guard.
    guard=((426,318),(418,431),(415,479,432,521,494,546),(700,620),(781,638,810,592,838,524),
           (905,366),(923,334))
    for color,width,dy in ((EDGE,36,1),('5d7e92',28,0),('bcdde2',7,-6)):
        with d.group(0,dy):
            d.line(color,width,*guard)
    casing(d,((784,568),(800,511),(824,463),(841,469),(822,523),(802,579)),M,2)
    bolt(d,801,545,8)

def spout(d):
    # Spout curves into a flared coupling. Use the same path and angled end face in closeups.
    stem=((94,538),(179,316),(202,250,257,244,316,244),(392,244))
    for c,w,x,y in [(EDGE,83,0,0),('365669',75,0,0),('859eaa',63,-3,-3),('e0ebec',40,-10,-10),
                     ('ffffff',10,-13,-13),('4b6b7c',7,19,19),('9eb7c0',4,24,24)]:
        with d.group(x,y):
            d.line(c,w,*stem)
    # Chamfers follow the local axis, so the small pressure port stays on the metal.
    with d.group(94,538,r=.366):
        d.oval('172431',0,0,41,10)
        d.oval(CHROME,0,-4,40,10,k=1)
        d.oval('142c3c',0,-4,33,7)
        d.rect('e3f5fc',-28,-193,2.4,179,.82)
        for j in (0,1,2,3):
            y=-130-13*j
            d.line('405667',7,(-40,y),(0,y+13,40,y))
            d.line('d7f3f2',3,(-40,y-1),(0,y+12,40,y-1))
        d.line('213649',2,(-38,-12),(0,-1,38,-12))
    d.rect('355263/91a4b5/264559',270,198,59,89)
    for i in range(6):
        d.rect(CHROME,266+i*10,199,8,90)
    # Safety bell at the joint.
    casing(d,((333,154),(372,188),(407,193),(407,302),(374,307),(333,345),(314,342),(310,323),
              (310,177),(315,158)), '526f80/213b4c/0f2539',4)
    d.line('98b3c0',5,(320,171),(320,326))
    d.rect('466277/0d1f32/365167',343,179,13,141)
    d.rect(CHROME,361,186,28,126)

def housing(d):
    # Die-cast mechanism behind the enamel cover.
    contour=((376,275),(376,163),(349,130,333,101,344,72),(353,32,391,14,433,15),
             (517,15,544,62,544,93),(563,97),(581,44),(598,35),(709,36),
             (730,40,751,66,748,89),(753,109),(800,150),(776,278),
             (699,300),(693,333),(609,333),(594,304),(527,304),(500,338),(391,327))
    casing(d,contour,'b0cacf/718c9e/364e63',8)
    bevel=((391,277),(390,150),(330,76,410,25,475,41),(530,54,523,98,533,115),
           (577,116),(599,58),(705,58),(723,111),(773,164),(749,264),
           (689,282),(682,314),(619,314),(607,285),(493,285),(475,316),(397,309))
    d.shape('1e4657/133245/122130',*bevel)
    d.line('e3f1e7',2,*bevel,bevel[0])
    for x,y in [(399,172),(560,134),(732,148),(593,272),(493,299)]:
        bolt(d,x,y,7)
    d.rect(CHROME,610,312,74,17)
    for i in range(4):
        d.rect('1b3b50',617+17*i,312,5,16)

def hood(d):
    contour=((370,286),(370,150),(319,81,350,2,430,3),
            (479,3,508,18,534,62),(553,77),(571,35),(590,18,633,17,697,19),
            (736,20,745,52,757,87),(855,162),(763,308),(685,272),
            (530,274),(477,341),(393,338),(367,329))
    casing(d,contour,'feb96d/f34e28/921e24',8)
    d.shape('fa6b30/e5301b/ab1823',(392,274),(391,142),(345,81,372,22,431,23),
            (505,23,501,95,560,105),(589,54),(702,45),(727,105),(826,172),
            (757,279),(683,244),(495,244),(457,311),(401,311))
    d.line('ffe8bc',7,(368,78),(386,12,450,16,485,37))
    d.line('feba7c',4,(580,50),(606,32,660,31,706,34),(735,74))
    d.line('ff9250',7,(394,292),(395,176),(440,132,484,134,521,134),(698,126),(794,192))
    d.line('a51c20',4,(395,299),(396,182),(440,140,484,142,521,142),(695,134),(789,197))
    for j in range(5):
        d.line('9a1f22',12,(608+19*j,174),(596+19*j,209))
        d.line('ff8140',3,(613+19*j,178),(602+19*j,210))
    with d.group(445,92):
        d.oval('9f2018',0,0,38)
        d.oval('e8482a',0,0,32)
        d.shape('fff1ca',(0,-21),(-12,-7,-24,14,0,20),(25,15,11,-6,0,-21))
        d.line('e19960',2,(8,1),(10,8,6,12,1,13))
    for x,y in ((412,241),(542,211),(713,89),(750,225)):
        bolt(d,x,y,8)

def inlet(d):
    # Supply approaches from the handle. The poppet seals the opening to the return below.
    path=((921,352),(748,195),(713,159,686,156,649,157),(639,178))
    for c,w in [(EDGE,60),('6994a3',54),('0d2635',46),('e27617',39),('ffd465',23)]:
        d.line(c,w,*path)
    d.rect('bbdce1/608999/314a5f',580,42,135,189)
    d.rect('0e2638/15374c',588,57,119,156)
    d.rect('65869a/d3e6ea/385971',594,42,109,16)
    for i in range(7):
        d.rect('234253',604+i*13,43,4,13)
    d.line('ffb53c',39,*path)
    d.line('9b4f16',6,(759,222),(917,366))
    d.line('ffef94',5,(922,338),(752,184),(721,149,686,145,660,148))
    d.rect('bf631b/ffb540/b65b14',589,161,117,45,.9)
    d.oval('c57129',630,162,38,15,.6,k=3)
    d.rect(CHROME,588,209,33,11)
    d.rect(CHROME,673,209,33,11)

def port(d):
    d.oval('e5ffff',120,507,13,14)
    d.oval('132835',120,508,11,12)
    d.oval(TEAL,120,507,7,8)
    d.oval('091926',120,506,4,5)

def chamber(d):
    d.oval('2f596f/aedbe0/39485a',444,101,95,79)
    d.oval('082434/154257/0a2234',444,98,84,69)
    d.rect('1c3b4e/3b6476',361,104,166,49)
    for x in [360,522]:
        d.rect(CHROME,x-11,108,22,15)
        bolt(d,x,114,7)
    d.line('ddf9ff',3,(362,79),(380,23,454,13,503,50))

def callout(d,u,x,y,r=23,c=TEAL,a=1):
    if a<.01:return
    p=u*1.1%1
    d.oval(c,x,y,r*2.4,r*2.4,.42*a,k=3)
    ring(d,x,y,r,c,r*.1,a)
    ring(d,x,y,r*(1+p*.68),c,r*.08,a*(1-p))
