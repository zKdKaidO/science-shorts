from core.khung_doc import *
Y='ffd46b'
B='51e0ff'
R='ec9555'
D='102238'
def blocks(d):
    d.rect('0e182e/527997/ffe8be',0,0,1080,1060)
    gen=np.random.default_rng(373)
    for j in range(2):
        for x in range(-51,1141,83):
            h=int(gen.uniform(128,376))-j*66
            d.rect(['637b91/9fb7be','415377/223550'][j],x,916-h,82,h)
            for k in range(3):
                for y in range(19,h,29):
                    d.rect('ffebb1',x+9+23*k,916-h+y,12,12,float(gen.uniform(.21,.93)))
def road(d):
    d.rect('263349/d5cab4/455264',0,0,1090,34)
    d.rect('736049/272434',0,34,1090,560)
    for x in range(0,1080,85):d.rect('ffedae',x,4,62,6)
    for x in (97,671):
        d.rect('232c40',x,-245,11,251)
        d.line('1d2c44',13,(x+5,-242),(x+12,-301,x+84,-290))
        d.oval('ffe7a5',x+86,-287,31,7)
        d.oval('fff5c5',x+86,-269,86,42,.89,3)
    with d.group(405,-44):
        d.shape('fadd5e/ce5632',(-173,0),(-145,-44),(-74,-54),(-20,-112),(106,-111),(147,-65),(184,-56),(184,6),(171,19),(-161,19))
        d.shape('436175/152439',(-52,-58),(-11,-103),(96,-103),(130,-60))
        d.line('fde084',10,(39,-104),(39,-58))
        for j in (-101,114):
            d.oval('111729',j,9,34,34);d.oval('b9cbdb/425064',j,9,21,21)
        d.oval('fff4ca',-137,-22,19,9)
def flood(p,h):
    with vector_layer(p.img) as d:
        stamp(d,blocks,0,0)
        stamp(d,road,0,h)
        d.rect('2cc4e1/164478',0,872,1080,h-872,.62)
        for j in range(8):
            x=np.arange(-20,1120,17)
            d.line('b8efff',4,*zip(x,872+j*8+np.sin(x*.031+2*p.t+j)*3),a=.87/(j+1))
        for j in range(13):
            x=19+101*j%838;y=876+((j*.281+p.t*.14)%1)*(h-878)
            d.line('80deed',2,(x,y),(x+53,y),a=.72)
        d.rect('eab863/eed3aa',848,707,53,390,k=1)
        for i in range(-15,24):d.rect('172035',850,871+i*9,36 if i%5==0 else 16,4)
    p.l(0,872,985,872,Y,5)
    p.tag('Mực nước',734,827,31,Y,1,261,D)
    p.l(650,h,915,h,W,6)
    p.tag(str(round((h-872)/9))+' cm',735,(h+872)/2,36,W,1,175,D)
    veil(p,566,1246);model(p,'Ví dụ',174)
def gravel(d):
    gen=np.random.default_rng(4)
    for j in range(7):
        for i in range(5):
            with d.group(340+89*i+j%2*21,1086-60*j,r=.52*sin(11*i+6*j)):
                d.oval(['ffd686/8c5245','e7d4af/685751','928391/42384a','e8864d/923f2d'][int(gen.uniform(0,4))],0,0,43,29)
                d.oval('f8e7b8',-11,-8,22,7,.36,3)
def jar(p):
    u=p.u if p.k==4 else 1;t=p.t
    h=1114-439*sm(u,.08,.54)
    with vector_layer(p.img) as d:
        d.rect('b6dce1/394558',255,647,541,505,.42)
        d.rect('60dff9/2357a9',271,h,509,1135-h,.92)
        if u<.47:d.line('88e2e4',29,(458,544),(373,623,350,h),a=.88)
        stamp(d,gravel,0,0)
        d.rect('71eafd',271,h,509,1135-h,.24)
        for j in range(27):
            x=301+81*j%441+9*sin(4*t+j);y=1121-((t*.27+j*.26)%1)*466
            if y>h+11:
                r=6+j%12;d.oval('ffffff',x,y,r,r,.84);d.oval('56afd2',x,y,r-2,r-2);d.oval('ffffff',x-5,y-5,3,3)
        d.line('d4faff',14,(259,651),(259,1111),(260,1155,312,1153),(756,1153),(793,1153,793,1112),(793,654))
        d.oval('c3ebf8',524,649,279,11,.76)
    model(p)
