from core.khung_doc import *
O='ff9d30'
C='bb4834'
I='ffdf82'
B='65dafa'
D='101528'
MET='506783/dbe6e7/4b5c77'
def sky(d):
    d.rect('141534/725179/ff9962',0,0,1080,992)
    d.oval('ffbc58',795,822,320,274,.94,3)
    d.oval('fff1a7',795,822,76,76)
    for j in range(3):
        x=np.arange(-20,1120,23)
        y=886+j*41+29*np.sin(x*.012+j*2)+17*np.cos(.029*x)
        d.shape(['975774/ef8f57','442e51/ab664e','402345/693949'][j],*zip(x,y),(1120,1320),(-30,1320))
    d.rect('663449/18132b',0,1000,1080,920)
    for j in range(7):
        for i in range(17):
            with d.group(72*i+(37*j)%71,988+31*j,r=(8-i)*.036):
                d.rect('d2ebfb/527398/242f51',-29,-7,59,17)
                d.line('eeeacc',2,(-29,-7),(31,-7))
def tower(d):
    d.oval('160e24',32,264,213,21,.8,3)
    d.shape(MET,(-26,-150),(23,-150),(45,271),(-49,271),k=1)
    d.rect(MET,-56,-215,112,105,k=1)
    d.rect('492238/ffb33c/6f4139',-48,-202,96,81,k=1)
    for i in range(9):d.rect('f2bf70',-43+i*10,-201,3,82)
    d.line('161834',5,(-56,-215),(56,-215))
def rotor(d):
    d.oval('4c5568/03091e',0,0,135,135)
    for j in range(13):
        with d.group(0,0,r=2*pi*j/13):
            d.shape('ffe7c9/7f8d99/414964',(0,0),(51,-21,98,-14,124,2),(117,43),(61,9,14,21,0,0))
    d.oval(MET,0,0,36,36);d.oval('464761',0,0,15,15)
def drum(d,c,z,f,t):
    d.oval('05071a',7,134,169,28,.94,3)
    d.rect(MET,-145,-115,290,232,k=1)
    d.oval('7a8d9f/243845',0,116,145,28)
    d.oval('b0c0cb/506a78',0,-115,145,32)
    d.oval('233346',0,-115,111,19)
    d.rect('2e3644/130d27',-122,-99,244,199)
    y=97-f*188
    d.rect('552536/'+c,-121,y,242,100-y)
    d.oval(c,0,y,121,10)
    d.oval('fff29b',-27+22*sin(t),y-1,71,3,.63)
    d.rect('ffefd5',-125,-101,6,200,.6)
    for j in range(9):d.line('fff0b6',4,(83,82-j*20),(114,82-j*20),a=.66)
def city(d,f):
    gen=np.random.default_rng(15)
    d.rect('0e1534',0,0,1080,1920,f*.78)
    for j in range(9):
        h=int(gen.uniform(92,350))
        with d.group(j*122,1124-h):
            d.rect('262b42/060d22',0,0,119,h)
            d.rect('07132a',22,-18,52,19)
            for y in range(16,h,32):
                for x in range(11,100,25):
                    d.rect('ffd58a',x,y,13,16,f*float(gen.random()>.24))
def tube(p,route,c,t=0):
    p.path(route,'020e24',44)
    p.path(route,'acb5bc',37)
    p.path(route,'33394c',28)
    p.path(route,c,17,.68)
    for j in range(10):p.dot(*along(route,(j*.1+t*.11)%1),6,I)
