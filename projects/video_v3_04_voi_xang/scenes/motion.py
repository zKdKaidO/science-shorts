"""Kinematics, pressure path and nozzle assembly."""
from .art import *

def ramp(u,a,b):
    if u<=a:return 0.
    if u>=b:return 1.
    t=(u-a)/(b-a)
    return t*t*(3-2*t)

def band(u,a,b,c,e):
    return ramp(u,a,b)*(1-ramp(u,c,e))

def arrow(d,x,y,h,sgn,c,a=1):
    if a<=0 or h<3:return
    d.line(c,5,(x,y),(x,y+sgn*h),a=a)
    d.shape(c,(x-9,y+sgn*(h-2)),(x,y+sgn*(h+10)),(x+9,y+sgn*(h-2)),a=a)

@lru_cache(48)
def route(nodes):
    ps=np.array(nodes,dtype=float)
    length=np.insert(np.hypot(*np.diff(ps,axis=0).T).cumsum(),0,0)
    return ps,length

def stream(d,points,u,c=PALE,speed=130,r=4,a=1,spacing=38,venturi=0.):
    if a<.005:return
    ps,length=route(points)
    s=np.arange((u*speed)%spacing,length[-1],spacing)
    if not len(s):return
    alpha=np.clip(np.minimum(s,length[-1]-s)/10,0,1)
    if venturi>0:
        # Area halves in the throat: fixed particle cadence, locally larger displacement.
        s=s+venturi*25*np.exp(-((s-114)/45)**2)*(s-114)/36
    x,y=[np.interp(s,length,z) for z in ps.T]
    dots(d,c,x,y,r*alpha,a)

def stretched(d,x,left_y,right_y,length):
    dx=sqrt(max(0,length**2-(right_y-left_y)**2))
    return x+dx,atan2(right_y-left_y,dx)

def trigger_shape(d):
    casing(d,((0,-14),(63,-10),(214,-11),(240,-16),(278,-20),(392,-16),
           (424,-13,439,-5,426,10),(415,22,320,20,265,21),(232,16),(74,11),(0,15),(-18,10,-18,-10,0,-14)),
           'ecf8f1/9db5c5/365064',4)
    d.line('fcffff',3,(33,-9),(204,-8),(289,-15),(407,-12))
    d.line('1b3349',4,(65,3),(190,5),(234,2))
    for j in range(7):
        d.line('4b6477',4,(297+14*j,13),(312+14*j,-6))
    bolt(d,0,0,12)
    d.oval('ff6426/f04026/9e1818',0,0,8)

def control(d,u,lift=1,drop=0,show=1,remove=0,mark=0,lock=1,release=0,spring=1):
    # The far end of the lever stays up during loss of support. One variable drives the whole valve train.
    xp=430
    yp=385+82*drop
    yr=467+65*(1-lift)
    xr,angle=stretched(d,xp,yp,yr,420)
    ym=yp+(yr-yp)*217/(xr-xp)-11
    op=max(0,min(1,(456-ym)/38))
    valve_y=209-38*op
    # Shadow and shaft of the spring-loaded valve.
    d.rect('738ba0/ebffff/486275',635,valve_y,24,ym-valve_y,k=1)
    d.rect('3c5365/7895a3/131e2b',625,289,44,53,k=1)
    d.rect(CHROME,619,294,56,14)
    d.rect(CHROME,621,331,52,11)
    d.rect('293e4c',634,342,26,3)
    d.rect('233c4d/e2eff3/465f70',626,ym-17,42,15)
    d.oval('132b3d',647,ym-2,18,4)
    d.oval('213a4a',647,valve_y,42,6)
    d.rect('cedde1/c79742/6f4540',601,valve_y-15,92,14)
    d.rect('fcf6ce',602,valve_y-15,90,3)
    d.rect('ca8316/fdf0b1/925c22',621,valve_y-27,52,13,k=1)
    # Hooked coil in compression. Ends stay attached to the valve top and cap.
    if spring>.001:
        a=(valve_y-27)
        with d.group(0,-(1-spring)*75):
            pts=[(647,59),(625,64)]
            for j in range(11):
                pts.append((624+46*(1-j%2),64+(a-66)*(j+1)/11))
            pts.extend([(647,a-1),(647,a)])
            for i,(a1,a2) in enumerate(zip(pts,pts[1:])):
                d.line('143246',7.6,a1,a2,a=spring)
                d.line('fff49f' if i%2 else 'bd781e',4.9,a1,a2,a=spring)
    if show>.005:
        with d.group(0,(1-show)*85):
            # Red sliding support, guided in the stationary bracket.
            d.rect('71192a/fb512c/892322',409,280,42,yp-280,a=show,k=1)
            d.rect('ffd88b',416,310,4,yp-309,a=show*.95)
            d.rect('d4362f',400,yp-23,60,34,a=show)
            d.oval('9f2531',430,yp+5,30,20,a=show)
            d.rect('475d6e/829da9/2e485b',388,294,84,27,a=show)
            d.rect('c8dfde',388,295,84,5,a=show)
            # The detent is withdrawn when the diaphragm pulls up.
            xx=430+43*release
            d.rect('96501a/ffda73/f09029',xx-9,338,67,11,a=lock)
            d.rect(AMBER,xx+39,324,18,38,a=lock,k=1)
            d.oval('fff29c',xx+48,344,4,a=lock)
            stamp(d,trigger_shape,xp,yp,1,r=angle,a=show)
    if mark>0:
        d.line('ffbd57',2,(375,385),(497,385),a=mark)
        d.line(TEAL,2,(769,yr),(891,yr),a=mark)
        callout(d,u,xp,yp,28,'ffad44',mark)
        callout(d,u,xr-13,yr,23,TEAL,mark)
        arrow(d,360,375,65,1,ORANGE,mark*drop)
    return op

def pipe(d):
    # Fuel leaving the poppet passes through this horizontal return.
    route=((674,248),(307,248),(226,249,201,274,177,331),(96,531))
    for c,w in [(EDGE,62),('627982',54),('263845',49),('c06727',43),('f7ad38',32)]:
        d.line(c,w,*route)
    d.line('fcd56d',5,(659,237),(309,237),(218,237,194,276,169,325),(87,528))
    d.line('ffa52b',49,(647,211),(647,250))

def venturi(d,m):
    if m<.001:return
    for dy in [1,-1]:
        with d.group(0,248,sy=dy):
            tip=23-14*m
            points=((464,24),(498,22,518,tip,534,tip),(546,tip),(574,tip,583,24,610,24),(610,30),(464,30))
            d.shape('436075/d5edef/758ea4',*points)
            d.line(EDGE,2,*points[:4])
            d.line('fafdf8',2,(476,26),(600,26),a=.75)
    d.rect('fff0a7',529,245,14,6,a=.65)

def lines_air(d):
    # One pressure tap, from the small port to the Venturi. The diaphragm is on the same circuit.
    line=((120,507),(192,322),(213,274,230,270,312,270),
          (342,270),(355,270,357,252,357,234),(357,173),(360,156,375,156,401,156),
          (517,156),(538,155,538,169,538,187),(538,238))
    for c,w in [(EDGE,21),('6eacb8',16),('062c3b',11)]:
        d.line(c,w,*line)
    d.line('4ad8df',2,*line)
    d.rect('0d3b46',531,219,14,18)
    d.line(TEAL,2.2,(538,214),(538,238))

AIR=((120,507),(192,322),(208,298),(235,278),(274,271),(343,270),(355,259),(357,172),(370,157),(518,156),(535,161),(538,174),(538,238))
GOLD=((647,213),(647,248),(309,248),(268,250),(238,259),(214,276),(197,296),(179,328),(96,529))
INTAKE=((927,355),(746,193),(714,167),(698,160),(665,156))
def pneumatic(d,u,mem=0,connection=1,lock=1,pull=0,empty=0,glow=0):
    if connection>0:
        # Upstream sensing chamber taps into pressure at the venturi via an independent branch.
        ln=((516,156),(547,156),(564,155,566,132,566,98),(566,77),(560,64,540,64,507,64))
        for c,w in ((EDGE,20),('649eb0',15),('123644',10)):
            d.line(c,w,*ln,a=connection)
        d.line('72e3df',3,*ln,a=connection)
    stamp(d,chamber,0,0)
    # Pressure is shown by the density and arrows at the same scale, not by an external vacuum.
    y=112-24*mem
    top=((371,111),(385,111,413,y,428,y),(460,y),(480,y,494,111,517,111),(510,66),
         (489,20,407,18,381,64),(371,111))
    d.shape('0c4159/2f95a7',*top,a=.93-.68*empty)
    if connection>.001:
        d.line('0f3244',12,(553,64),(493,64),a=connection)
        d.line(TEAL,3,(553,64),(493,64),a=connection)
        stream(d,((493,64),(553,64),(566,84),(566,137),(550,154),(532,158)),u,TEAL,145,3.8,
               connection*empty*(1-pull),31)
    for j in range(11):
        d.oval('9afcfd',396+(j%6)*18+sin(u*2+j)*3,58+19*(j//6)+cos(u*1.7+2*j)*4,
               2.8,a=max(.06,1-empty*(1.3 if j%4 else .1)))
    if lock>0:
        # A single lever principle: rising diaphragm pulls a short inclined link and retracts detent.
        d.rect('899ca7/ffdf81/986131',438,y,12,185-y-21*pull,a=lock,k=1)
        d.line('101f2e',20,(444,179-22*pull),(490,206-22*pull),(490+43*pull,319),(478+43*pull,344),a=lock)
        d.line('ffd77a',11,(444,179-22*pull),(490,206-22*pull),(490+43*pull,319),(478+43*pull,344),a=lock)
        d.oval('c9722e',490,206-22*pull,10,a=lock)
        d.oval('ffe9b1',490,206-22*pull,5,a=lock)
    film=((367,111),(395,111,406,y,430,y),(458,y),(484,y,494,111,522,111))
    d.line(EDGE,16,*film)
    d.line('f36a32',10,*film)
    d.line('ffde78',3,*film)
    d.rect('f69a37/fff1ad/ffb046',427,y-7,34,14)
    if glow>.001:
        for x in [405,478]:
            for sign in [-1,1]:
                h=20+(8 if sign<0 else -9)*empty
                a=.72*glow*(.7+.3*sin(u*5+x))
                arrow(d,x,y-sign*(h+14),h,sign,'8cfff1' if sign>0 else 'ffdd71',a)

def outlet_flow(d,u,h):
    if h<=.01:return
    with d.group(94,538,r=.366):
        d.shape('ffda69/e9820f/9a4218',(-25,0),(25,0),(20,53,23,102,7,144),(-28,144),(-30,126),(-27,97,-22,65,-25,0),a=.73*h)
        d.line('ffe880',6,(8,0),(2,57,4,77,-2,119),a=.8*h)
        stream(d,((0,8),(-3,78),(-6,126)),u,'fffbd7',310,4.3,.97*h,33)

def tank(d,u,level):
    # Rear cut edge of filler neck is below the nozzle, contents in front.
    d.shape('091729/2c5267/0b2033',(-87,427),(192,431),(249,556),(301,604),
            (316,766),(262,807),(-129,807),(-162,764),(-135,522))
    d.line(CHROME,19,(204,424),(244,553),(275,594,315,601,315,661),(315,723))
    d.line('1b354a',8,(200,421),(232,553),(302,611,308,646,309,758))
    d.line('ffa948',8,(194,428),(207,423),(234,416))
    d.rect('222f3c/a8c3d0/314854',185,413,58,15)

def fluid(d,u,y):
    wave=[(-122+i*8.4,y+sin(i*.45+u*4)*2.8+sin(i*.23-u*6)*1.5) for i in range(42)]
    d.shape('ffb333/a84c15/332027',*wave,(245,561),(298,623),(301,738),(273,790),(-116,790),a=.76)
    d.line('ffe787',4,*wave)
    d.line('ffe9b5',1.6,*[(x,f+6) for x,f in wave],a=.64)
    for i in range(7):
        beat=(u*.5+i*.213)%1
        d.oval('ffedc4',i*42-68+sin(u*2+i)*5,y+108*(1-beat)+3,3.5,a=.46*sin(pi*beat))
