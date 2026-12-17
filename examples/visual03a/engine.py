from math import pi, sin, cos, sqrt, atan2, exp
from core.visual import ease, seg
STEEL='536977/baccd1/f4f0db'
EDGE='31485b/8c9da2/354857'
DARK='0c1929'
def motion(t):
    angle=t*pi/2
    dx=109*sin(angle)
    cy=714-109*cos(angle)
    return angle,270+dx,cy,cy-sqrt(260**2-dx**2),int(t//2)%4

def valve(t,side):
    return 30*sin(pi*seg(t,0 if side<0 else 6,2 if side<0 else 8))**2

def bearing(d,x,y,r):
    for f,c in [(1,DARK),(.94,STEEL),(.7,EDGE),(.48,'173144'),(.32,'91adba/435263')]:
        d.oval(c,x,y,r*f)

def draw(d,t):
    S,O,L,R=d.shape,d.oval,d.line,d.rect
    angle,x,y,p,stage=motion(t)
    R('193549/10243a/071522',0,0,540,960)
    for i in range(24):
        R('6193a7',0,i*44,540,1,.09)
        R('6193a7',i*44,0,1,960,.09)
    O('354c5f',270,714,199)
    O('0a1b2a',270,714,182)
    O('203549',270,714,158)
    R(DARK,149,209,242,455)
    for s in [-1,1]:
        with d.group(270,0,0,s,1):
            R(EDGE,120,203,42,432,k=1)
            R(STEEL,120,215,7,401,k=1)
            for j in range(11):
                R('728fa1/1d3448',155,249+j*30,31,12)
            R(STEEL,119,587,57,45,k=1)
            bearing(d,148,608,13)
    R('8298a1/435c6b',92,112,356,119)
    R('253b49',88,221,364,10)
    top=p-60
    gas=['238bc6/69dded','3acde2/196aaa','ffda50/e64617','b0998c/655562'][stage]
    R(gas,150,231,240,top-231,.85)
    if stage==2:
        O('fffbc3',270,233+(top-231)*.44,116,(top-231)*.49,.96*exp(-(t-4)*1.55),3)
    if stage==2:
        # Burning region expands from the ignition point.
        reach=ease(t,4,4.41)
        O('fffac4',270,243+(top-245)*.39*reach,113*reach,6+(top-245)*.43*reach,.82*(1-ease(t,4.29,5.48)),3)
    for i in range(44):
        X=158+hash(i*87)%220
        Y=235+(top-241)*(.07+.87*((i*.618+.055*sin(i+t*3))%1))
        O('fff5c5',X,Y,1.8,a=.42)
    for s in [-1,1]:
        lift=valve(t,s)
        with d.group(270,0,0,s,1):
            gascolor='40c5eb' if s<0 else 'ec8b4e'
            S('7c939e',(72,117),(262,117),(262,193),(125,193),(112,229),(31,229),(31,171),(31,117,72,117))
            S('12283c',(81,132),(262,132),(262,182),(119,182),(99,223),(45,223),(45,170),(45,132,81,132))
            S(gascolor,(81,132),(262,132),(262,182),(119,182),(99,223),(45,223),(45,170),(45,132,81,132),a=.24+.56*lift/30)
            if lift>0:
                R(gascolor,45,218,54,13+lift,.85)
                for j in range(7):
                    q=(s*t*1.6+j/7)%1
                    X=92+19*ease(q,.36,.58)
                    Y=167+128*q
                    if Y<top-5 and (Y<191 or Y>232):
                        O('fff9c1',X,Y,2.8,a=lift/30)
                for j in range(3):
                    X=124+((s*t*95+j*44)%132)
                    with d.group(X,155,0,s,1):
                        L('fff8d4',4,(-8,-10),(3,0),(-8,10),a=lift/30)
            R(EDGE,55,67,34,64,k=1)
            R(STEEL,66,36+lift,12,190,k=1)
            for j in range(5):
                Y=45+lift+j*(63-lift)/5
                L('b3cbd1',4,(50,Y),(94,Y+5))
            R(STEEL,43,34+lift,58,10)
            S('c4d1ce/506470',(66,192+lift),(78,192+lift),(81,211+lift,112,214+lift,112,230+lift),
              (32,230+lift),(32,220+lift,65,210+lift,66,192+lift))
    R('c7dae0/ffffff/a2acb2',254,72,32,122,k=1)
    for j in range(5): R(STEEL,247,85+14*j,46,8)
    R(EDGE,245,157,50,65,k=1)
    R('f0e2bc',264,215,12,27)
    L(STEEL,5,(287,220),(287,250),(276,250))
    if 4<=t<4.21:
        L('fffcea',5,(271,241),(265,249),(279,245),(277,251))
    with d.group(270,714,angle):
        S(EDGE,(-42,-111),(0,-159,42,-111),(48,42),(111,86),
          (60,150,-60,150,-111,86),(-48,42))
        for s in (-1,1):bearing(d,s*54,85,15)
        bearing(d,0,0,43)
    R('c0cacc/637889/25384c',152,top,236,101,k=1)
    for j in range(3):R(DARK,152,top+10+j*10,236,5)
    R('d9e4e2',152,top,236,5)
    for i in range(3):
        R('89949b',154,top+11+i*10,231,1.8)
    for s in (-1,1):
        for i in range(4):
            O('2b4050',270+s*(50+16*i),top+45,4)
    with d.group(270,p,-atan2(x-270,y-p)):
        S(STEEL,(-24,0),(24,0),(13,83),(21,225),(35,260),(-35,260),(-21,225),(-13,83),k=1)
        L('465d6e',12,(0,42),(0,218))
    bearing(d,x,y,39)
    bearing(d,270,p,28)


