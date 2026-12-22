from core.khung_doc import *
Y='ffda71'
A='6be7f7'
O='ff9261'
R='ff8586'
D='091224'
M='415066/b1c2cd/354665'
def atom(p,e,x,y,r=56,alpha=1):
    if alpha<.01:return
    c=dict(C='131524',O='e86160',Ca='428cbb')[e]
    p.glow(x,y,r*3,r*3,'ffcc56' if e=='C' else c,.39*alpha)
    p.ball(x,y,r,c,alpha)
    if e=='C':p.dot(x,y,r+1,Y,alpha,6)
    p.tag(e,x,y,round(r*.9),Y if e=='C' else W,alpha,r*1.83)
def groupco(p,x,y,r=41,a=1):
    for j,s in enumerate(('O','C','O')):atom(p,s,x+2.1*r*(j-1),y,r,a)
def count(p):
    k,t=p.k,p.t
    left=sm(t,1.43,3.89) if k==5 else 0
    gas=sm(t,4.43,8.43) if k==5 else 0
    rise=sm(t,8.71,11.6) if k==5 else 0
    if k==4:
        gas=left=0
        p.glow(521,940,1032,394,O,.39)
    for j,(s,x,y,X,V,a) in enumerate([('Ca',207,858,209,903,0),('O',370,858,338,903,3.57),('C',522,858,710,816,2.14),('O',674,858,582,816,4.02),('O',825,858,838,816,4.54)]):
        f=left if j<2 else gas
        w=sm(t,a,a+.41) if k==3 else 1
        u=mix(x,X,f);v=mix(y,V,f)-rise*(0 if j<2 else 92)
        if k==5 and j in (2,3):
            v+=(-92 if j==2 else 63)*sin(f*pi)
        if s=='C' and k==3:
            h=sm(t,5.38,6.44)
            p.dot(u,v,79+6*sin(t*4),Y,h*.82,4)
        atom(p,s,u,v,57,w)
    if k==5:
        p.tag('CaO  ·  Rắn',291,1006,42,A,left)
        p.tag('CO₂  ·  Khí',718,960-rise*61,43,Y,sm(t,8.16,8.75))
        p.tag('CaCO₃ → CaO + CO₂',518,1131,61,W,sm(t,8.07,9.16))
    elif k==4:
        p.tag('Nung đá vôi',510,661,46,O)
        arrow(p,530,998,293,1082,A,p.q);arrow(p,530,998,749,1082,Y,p.q)
    else:
        p.tag('CaCO₃',522,664,72,W)
        for x,s,c,at in [(191,'1 Ca',A,.65),(511,'1 C',Y,2.26),(777,'3 O',R,4.78)]:p.tag(s,x,1022,55,c,sm(t,at,at+.51))
        p.tag('Sơ đồ đếm nguyên tử',518,1134,35,W)
def weight(p,value,y=1048):
    with vector_layer(p.img) as d:
        d.rect(M,180,y-95,685,25)
        d.rect('9ba7b6/455163',258,y-70,534,158)
        d.oval('d3e3e6',412,y+10,97,76)
        for j in range(17):
            a=-2.56+j*.126
            d.line(D,3,(412+78*cos(a),y+24+68*sin(a)),(412+68*cos(a),y+24+57*sin(a)))
    a=-2.56+value*.02016
    p.l(412,y+24,412+70*cos(a),y+24+65*sin(a),'ad292b',8)
    p.dot(412,y+24,9,D)
    if p.k!=6 or p.t>10.32 or p.t<5.67:p.tag(str(round(value))+' kg',647,y+9,47,Y,1,213,D)
def solid(p,x,y):
    with vector_layer(p.img) as d:
        for k in range(15):
            a=x-88+k%5*46;b=y-19-31*(k//5)
            d.oval('faf5ee/898d90',a+14*sin(k),b,24+7*cos(k),19)
        d.shape('dcebf2/466579',(x-144,y-46),(x+144,y-46),(x+100,y),(x-100,y))
def calc(p):
    t,k=p.t,p.k
    if k==6:
        v=sm(t,5.52,10.39)
        weight(p,100-44*v)
        solid(p,526,954)
        if t<5.58:
            atom(p,'C',522,810,39)
            p.tag('CaCO₃  ≈  100 u',518,685,57,W)
        else:
            a=sm(t,9,9.32)
            atom(p,'Ca',378,791,54,1-a);atom(p,'O',650,791,54,1-a)
            p.tag('40  +  16',423,652,55,W)
            p.tag('= 56 u',718,652,55,Y,sm(t,8.4,9.07))
            p.tag('100 kg × 56/100',513,775,51,W,a)
        model(p,'Ví dụ',155,590)
    if k==7:
        for j,(e,x) in enumerate(zip(('O','C','O'),(262,512,762))):
            atom(p,e,x,712,68)
            p.tag('12' if j==1 else '16',x,842,55,Y if j==1 else R,sm(t,3.52 if j==1 else 6.4,4.03 if j==1 else 7.37))
        for x,s,a in ((242,'12',3.6),(505,'+ 2 × 16',7.04),(791,'= 44 u',9.66)):
            p.tag(s,x,957,55,W,sm(t,a,a+.5))
        p.tag('100 kg × 44/100',404,1094,49,A,sm(t,11.19,11.99))
        p.tag('≈ 44 kg',775,1094,49,Y,sm(t,14.1,14.7))
    if k==8:
        f=sm(t,1.76,3.37)
        weight(p,56+44*f)
        solid(p,355,953)
        y=736+133*f
        p.box(674,y,245,164,'96c2d4',.29,24)
        p.rect(674,y-87,160,14,'b8dae3')
        groupco(p,674,y,32)
        p.tag('Trừ bì',676,y+56,29,W)
        if t>2.03:
            p.tag('56 kg + 44 kg',354,613,50,W,sm(t,2.03,2.63))
            p.tag('= 100 kg',761,613,50,Y,sm(t,4.33,4.85))
def kiln(p):
    k,t=p.k,p.t
    switch=sm(t,4.55,6.32) if k==1 else sm(t,8.71,10.32)
    with vector_layer(p.img) as d:
        d.rect(M,419,715,322,275)
        d.rect('293044',436,741,287,219)
        d.rect('c96133/ff9c49',455,759,248,180)
        for j in range(12):
            d.rect('af431b',456+j*21,757,9,180,.33)
            d.oval('e9dac1/996544',470+j*19,903-17*cos(t*2+j),16,17)
        d.rect(M,704,676,53,279,k=1)
        d.rect(M,384,1001,391,21)
        d.rect(M,449,986,49,22)
        d.rect(M,662,986,49,22)
        d.rect('f05321/ff9024/ffd980',429,940,319,12)
    p.tag('Lò nung',583,817,42,W,1,211,D)
    p.glow(561,946,547,192,O,.48)
    p.tag('Nhiên liệu',252,714,41,O,1-switch)
    p.tag('Điện sạch',252,714,41,A,switch)
    p.flow([(153,789),(415,789)],O,6,8,.44)
    p.tag('Đá vôi',221,930,41,W)
    p.flow([(149,989),(346,989),(419,899)],Y,5,7,.24)
    x=(t*.31)%1
    atom(p,'C',169+207*x,988-41*x,30,1 if k==1 else sm(t,4.98,6.32))
    if k==1:
        p.tag('Cùng nhiệt độ',513,1128,42,O,sm(t,7,8.92))
        p.tag('CO₂',828,627,66,Y,sm(t,10.23,11.55))
        groupco(p,835,814,34,p.q)
        model(p,'Giả định',164)
    else:
        p.tag('CO₂ từ nhiên liệu',590,621,37,O,1-switch)
        groupco(p,846,694,29,(1-switch)*sm(t,3.2,4))
        groupco(p,852,887,29,sm(t,5.7,6.79))
        p.tag('CO₂ từ đá',778,1121,42,Y,sm(t,6,7.24))
        model(p)
def capture(p):
    t=p.t;q=p.q
    if t<6.14:
        plate(p,'clinker','Clinker  ·  Amit Kenny  /  CC BY-SA 4.0',1402,(.54,.52),.16)
        veil(p,758,1110,strength=.91)
        p.box(530,1030,756,116,D,.88)
        v=sm(t,1.86,3.38)
        p.rect(511-137*v,1001,684-274*v,22,Y)
        p.rect(854-137*v,1001,274*v+1,22,A)
        p.tag('Clinker',341,1052,35,Y);p.tag('Vật liệu thay thế',724,1052,31,A,v)
        model(p,'Minh họa tỉ lệ',212)
    else:
        p.box(523,855,151,420,M.split('/')[0],1,55)
        for y in range(732,995,21):p.rect(525,y,129,9,'b5ced1')
        p.tag('Tách khí',522,624,43,W)
        p.box(793,1005,213,202,'467a9a',.63,32)
        p.flow([(124,858),(442,858)],Y,6,8,.35)
        p.flow([(593,776),(854,776),(854,644)],W,4,6,.35)
        p.flow([(596,921),(704,921),(778,987)],A,4,7,.35,q)
        groupco(p,241,783,39)
        groupco(p,791,1024,31,q)
        p.tag('Thu giữ',787,1151,41,A,q)
        p.tag('Khí còn lại',818,835,33,W)
        model(p)
