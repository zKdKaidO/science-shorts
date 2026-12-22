from .scene_01 import *

def layer(d,j):
    rng=np.random.default_rng(12+j)
    d.rect('296387/124060' if j%2 else '512e29/97523c',0,0,1080,70)
    for i in range(2):
        for n in range(24):
            x=n*46+i*23;y=17+i*35
            d.oval('f1d597/9c6242' if j%2 else 'ce7854/974127',x,y,20,15 if j%2 else 10)
            d.oval('ffd8a3',x-4,y-6,10,3,.53)
def section(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    collapse={8:sm(t,p.at-2,p.end-2),9:1-.33*q,10:.67*sm(u,.24,.57)}.get(k,0)
    h=715+collapse*135
    with vector_layer(p.img) as d:
        stamp(d,blocks,0,h-715)
        y=1166
        for j in range(6):
            z=1 if j%2 else 1-.63*collapse
            y-=70*z;stamp(d,layer,0,y,sy=z,args=(j,))
        d.rect('1d2842/66554a',0,h,1086,33)
        for x in range(0,1080,101):d.rect('ffedb8',x,h+5,77,6)
        if k==7:
            d.rect('0f2236',132,674,58,385)
            d.rect('77c2de',145,722,31,337)
            d.rect('c8723d/71352b',109,622,103,91)
    veil(p,643,1196)
    model(p,'Mô phỏng',236 if k!=7 else 375)
    if k==5:
        p.tag('Cát và sỏi',395,787,32,W,1,456,D)
        p.tag('Hạt sét',669,842,32,Y,q,307,D)
    if k in (6,7):
        s=.59-.34*(q if k==7 else 0)
        if k==7:p.flow([(161,1051),(161,676),(64,676)],B,7,8,.27)
        a=q if k==6 else 1
        p.rect(532,779,621,47,'1d1e2d')
        p.tag('Cùng sức nặng',532,780,26,W)
        for x,c,r,label in ((362,B,s,'Áp lực nước'),(704,R,1-s,'Khung hạt')):
            arrow(p,x,816+288*r,x,816,c,f=a,a=a,w=25)
            p.tag(label,x,1104,32,c,a,313,D)
    if k>=8:
        for j in range(15):p.l(j*77,716,43+j*77,716,Y,5)
        p.tag('Ban đầu',758,663,29,Y,1,208,D)
        if h>747:
            arrow(p,525,718,525,h,W,w=11)
            if k==10:p.tag('Lún còn lại',339,760,33,W,q,318,D)

@directed
def scene(p):
    k,t,q,u=p.k,p.t,p.q,p.u
    bed(p,'081326/255269/0c192a')
    if k in (1,2,12):
        f=sm(t,p.at-.7,p.at+2.2) if k!=12 else sm(u,.63,.94)
        flood(p,962+90*f)
        if k==2:p.tag('10 cm + 10 cm = 20 cm',510,1143,44,Y,sm(u,.76,.86),768,D)
    elif k==3:
        plate(p,'pole','San Joaquin, California  ·  USGS',266,lock=True,y=837)
        p.tag('Mặt đất',211,768,34,Y)
        for j,(year,y) in enumerate([('1925',563),('1955',810),('1977',1118)]):
            mark=y;y=max(629,min(1062,y))
            a=sm(t,1.59+j*1.31,2+j*1.31)
            p.tag(year,837,y,42,Y,a,192,D)
            p.l(739,y,515,mark,Y,4,a);p.dot(514,mark,6,Y,a)
    elif k==4 or (k==5 and u<.26):jar(p)
    elif k==11:
        with vector_layer(p.img) as d:
            d.rect('b97647/513333',0,793,1080,366)
            d.rect('075d7d/104566',0,957,1080,202)
            d.rect('282b3c',732,696,117,416)
            d.rect('61cbdf/276890',752,956,72,156)
            d.rect('c5d7d4',769,647,12,393)
            d.line('ffdeb2',17,(163,812),(233,675),(291,810))
            d.rect('ffbe4e/bc5723',156,656,166,53)
            d.line(Y,3,(301,682),(767,682))
        for j,(y,c,name) in enumerate([(884,Y,'Cao độ đất'),(1112,B,'Nước giếng')]):
            p.tag(name,208,y,32,c,q,278,D)
            xy=[(359+n*11,y-37+12*sin(n*.18+j)+n*(1+j)) for n in range(1+int(31*sm(u,.19,.82)))]
            p.path(xy,c,6,q)
        model(p,'Ví dụ đo cùng thời điểm',345)
    else:section(p)
