from core.khung_doc import *
O='ff9045'
B='54c8ff'
Y='ffdf61'
D='081b31'
def strainer(d):
    d.oval('092036',524,1110,415,48)
    d.oval('153549',524,1100,405,37)
    d.shape('82431d/fdd272/844e24',(119,785),(132,948,286,959,525,959),(777,959,917,930,934,785),(899,785),(871,902,771,903,524,903),(272,903,210,895,154,785))
    d.oval('d28036/ffe5a0',526,787,412,89)
    d.oval('522d20/99502f',526,788,396,74)
    for j in range(13):
        x=208+52*j
        d.line('ffce6c',18,(x-23,811),(x-16,889),(x,935))
        d.line('fff2bf',5,(x-26,811),(x-19,889),(x-3,935))
    for i in range(3):d.line('ddb36b',7,(160+i*24,850+30*i),(336,896+28*i,744,896+28*i,907-i*24,850+30*i))
def rice(p,u):
    with vector_layer(p.img) as d:
        stamp(d,strainer,0,0)
        for j in range(36):
            x=245+(j*147%535)
            with d.group(x,716+j*73%105-218*(1-sm(u,j*.009,.34+j*.008)),r=sin(7*j)):
                d.oval('fffee6/e2bc79',0,0,28,12)
                d.line('fff8e1',3,(-22,-3),(8,-6,19,-2))
        for j in range(12):
            f=sm(u,.39+j*.026,.68+j*.026)
            d.oval('fff0ce',234+(j*5%11)*52,805+f*(292+j%4*6),9,6)
def fluff(d):
    rng=np.random.default_rng(423)
    for j in range(74):
        h=rng.uniform(200,1520)
        with d.group(rng.uniform(0,1080),h,r=rng.uniform(0,pi)):
            y=rng.normal(0,83);w=5+j%6*3
            d.line('031421',w+9,(-805,15),(59,y+15,805,15),a=.51)
            d.line('a6d6eb',w,(-805,0),(59,y,805,0),a=.18+.009*j)
            d.line('fffaed',w*.23,(-805,-w*.25),(59,y-w*.25,805,-w*.25),a=.21+.008*j)
def accordion(d):
    for j in range(12):
        x=93+71*j
        d.rect('658797/fff8de/789faf',x,688,71,378,k=1)
        for i in range(7):d.line('ffffff',2,(x+8*i,688),(x+8*i,1065),a=.13)
    for a in (665,1054):d.rect('efab50/8d561d',63,a,910,36)
    for x in (63,944):d.rect('be7626/ffcf65/9c5616',x,666,30,421,k=1)
def obstacle(d):
    d.oval('000618',590,905,234,189,.8,3)
    d.oval('fff2ce/bbcac7/6b93a5',569,884,129,129)
    for i in range(160):
        r=116*sqrt((i+.5)/160)
        d.oval('315667' if i%3 else 'fffeea',569+r*cos(2.4*i),884+r*sin(2.4*i),3+i%7,3+i%7,.25)
    d.oval('fdf4d4',529,805,81,40,.55,3)
def passing(x,j=1):
    return 884-j*(44+101*exp(-((x-569)/191)**2))-(j-copysign(1,j))*62
def field(p):
    t=p.t
    with vector_layer(p.img) as d:
        stamp(d,obstacle,0,0)
        v=1 if p.k!=4 else sm(t,0,p.at+1.1)
        for j in (-1.45,-1,1,1.45):
            end=1070*v
            if end<34:continue
            line=[(x,passing(x,j)) for x in range(0,int(end),16)]
            d.line('90e8ff',4,*line,a=.54)
            for n in range(9):
                x=(n*122+t*168)%1100
                if x<end:d.oval('b5efff',x,passing(x,j),6,5)
    p.tag('Sợi lọc',568,884,34,D)
def touch(p,mode,f):
    if mode==0:
        x=115+273*f;y=884-10*sin(f*pi);r=52;c=O
        p.l(71,884,x,y,c,6,.68)
    elif mode==1:
        # Stop at first surface contact. The trajectory shows the extrapolated centre.
        end=next(q for q in range(120,570) if hypot(q-569,passing(q)-884)<=161)
        x=mix(110,end,f);y=passing(x);r=32;c=B
    else:
        x=166+403*f;y=1084-57*f+min(1,10*(1-f))*(19*sin(23*f)+21*sin(73*f));r=14;c=Y
    p.ball(x,y,r,c)
    if mode==1:
        p.dot(x,y,8,'002e54')
        p.dot(x,y,5,W)
        if p.k==6 and p.q:
            p.l(x-9,y+6,x-76,y+73,W,4,p.q)
            p.tag('Tâm',x-113,y+97,36,B,p.q,168,D)
    if f>.98:p.glow(x+(mode==0)*r,y+r*(mode==1)-r*(mode==2),60,60,c,.85)
def sedan(d):
    d.rect('7b9bb5/375177',0,697,1080,471)
    for j in range(13):d.rect('ece8d8',j*97,896,60,5)
    for j in range(7):d.rect('675457/a9937e',600+j*73,675,70,109)
    d.rect('ededcd',594,782,486,6)
    d.rect('ffcd6d',0,1068,1080,8)
def car(d):
    d.oval('081322',0,13,242,143,.84,3)
    for a in (-121,108):
        for b in (-82,68):d.rect('0c1725',a,b,63,23)
    d.shape('b4fcff/148bcb/064078',(-157,-80),(135,-80),(194,-77,194,81,133,81),(-139,81),(-201,74,-195,-74,-157,-80))
    d.shape('0f243c/335b7b',(-119,-63),(73,-63),(114,-40,119,42,73,63),(-119,63),(-156,36,-148,-47,-119,-63))
    d.rect('2289c0/9eedff/2395c9',-89,-62,127,124)
    for j in (-1,1):
        d.oval('fff59b',154,51*j,13,17)
        d.line('82ddff',16,(73,j*73),(52,j*100))
        d.oval('7fdefe/2776a0',54,j*99,10,16)
        d.oval('ff4d2a',-166,48*j,8,16)
