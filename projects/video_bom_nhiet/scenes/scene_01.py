from core.khung_doc import *
B='67d5fc'
O='ff953f'
Y='ffdc62'
M='667488/e2e7eb/4f6583'
D='121934'
def room(d):
    d.rect('082146/356887/101d31',0,0,540,1920)
    d.rect('351f37/ba6642/180f22',540,0,540,1920)
    for x in range(-10,540,84):
        d.rect('597890/25405a',x,720+71*cos(x),80,461)
        for y in range(799,1150,63):
            for j in range(3):d.rect('d2e2ee',x+6+j*24,y,14,29,.19)
    d.rect('29506a/2b2840',0,1076,540,364)
    d.rect('bb8144/382837',540,1076,540,364)
    d.rect(M,478,604,72,519,k=1)
    d.rect('301c2e',857,764,15,303)
    d.oval('411d23',865,1067,69,17)
    d.oval('ffc259',863,815,187,295,.52,3)
    d.shape('ffe2a3/fbb046',(798,787),(833,679),(900,679),(949,787))
    d.rect('8c4236/6e3540',602,977,232,122)
    d.rect('ec966d/bf5544',588,1028,266,72)
    d.rect('8e4539',577,988,45,110)
    d.rect('863c3f',808,988,45,110)
def token(p,x,y,elec=False,show=True):
    p.box(x,y,78,106,D,1,13)
    if show:
        with vector_layer(p.img) as d:
            d.rect('ffe96d/f9ae2a' if elec else 'ffb257/fa6234',x-33,y-48,66,96)
            if elec:d.shape(D,(x+7,y-34),(x-21,y+4),(x,y+4),(x-5,y+37),(x+22,y-4),(x+4,y-4))
            else:
                for j in (-16,0,16):
                    a=x+j
                    d.line(D,6,(a,y+26),(a+17,y+1,a-14,y-6,a,y-25))
def cup(d):
    d.oval('0a0f22',347,1089,221,32)
    d.rect('2568af/46c6d8',173,836,343,232)
    d.oval('a9e7fa/4ca6ea',344,836,174,36)
    d.oval('5196b3/91e1ff',344,1064,175,35)
    d.line('cbeffa',14,(167,746),(167,1045),(168,1111,518,1111,518,1047),(518,746))
    d.oval('c5f1ff',343,745,180,28,.32)
    d.line('d8ffff',10,(203,808),(203,1024),a=.65)
def hx(p,hot):
    x=327 if not hot else 618
    with vector_layer(p.img) as d:
        d.rect(M,x-105,715,210,299)
        for j in range(9):d.rect('29394e',x-93+j*21,733,16,263)
        pts=[(x-73+146*(i%4 in [1,2]),746+46*(i//2)) for i in range(12)]
        d.line('452733',32,*pts)
        d.line(O if hot else B,24,*pts)
        d.line('fff4c9',3,*pts,a=.69)
    for i in range(13):
        f=(i/13+p.t*.21)%1
        p.dot(*along(pts,f),6,W,.93 if hot else .65,3 if f>.25 and not hot else 0)
def wall(p):
    with vector_layer(p.img) as d:stamp(d,room,0,0)
    veil(p,548,1147)
    p.tag('Ngoài trời',245,669,35,B,1,325,D)
    p.tag('Trong nhà',718,669,35,Y,1,318,D)
def label(p,s):
    p.tag(s,514,1156,37,W,1,823,D)
