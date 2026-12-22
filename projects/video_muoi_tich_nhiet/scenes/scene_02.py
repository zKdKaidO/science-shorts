from .scene_01 import *
@directed
def scene(p):
    k,t,u,q=p.k,p.t,p.u,p.q
    bed(p,'101028/42334a/0c1726')
    if k in (1,3,11):
        if (k==1 and t<4.62) or (k==3 and t<2.5):
            plate(p,'tower','Crescent Dunes  ·  Random Tree  /  CC0',1620,(.37,.49),.12)
            return
        with vector_layer(p.img) as d:
            stamp(d,sky,0,0)
            stamp(d,tower,516,852)
            if k==1:
                d.rect('071534',0,0,1080,1920,.62)
                stamp(d,rotor,787,929,.87,t*1.3)
            if k==3:
                for j,x in enumerate((159,307,837)):
                    y=1029-31*j
                    a=atan2(685-y,516-x)
                    with d.group(x,y,r=(a+pi/2)/2):
                        d.rect(MET,-71,-11,142,24)
                        d.line('e9feff',6,(-73,-11),(73,-11))
                    d.line('fff53b',6,(x,608),(x,y),a=sm(u,.28,.5))
                    d.line('ffffbd',6,(x,y),(515,689),a=sm(u,.48,.69))
                d.oval('ffdc73',516,686,185,202,q,3)
            if k==11:
                if u<.355:
                    for x,c in [(290,C),(740,O)]:
                        with d.group(x,1005,s=.74):drum(d,c,0,.68,t)
                else:city(d,sm(t,p.at-.65,p.at+.9))
        veil(p,530,1191,'0b1024');model(p)
        if k==1:p.tag('Máy phát',770,1107,31,I)
    elif k==4:
        with vector_layer(p.img) as d:
            for i in range(5):
                x=474+83*i
                d.rect(MET,x,654,80,457,k=1)
                d.rect('ffc243',x,654,22,457,q)
                d.rect('331327',x+25,654,38,457)
                d.rect(C,x+26,654,35,457)
                d.rect(O,x+26,654,35,457,sm(t,p.at+.4,p.at+1.82))
                for j in range(7):d.oval('fff2ab',x+45,674+(t*96+j*67)%418,6,8)
            for j in range(8):d.line(I,6,(0,462+j*112),(477,698+j*48),a=sm(t,1.63,4.65))
        p.glow(467,872,242,433,O,.58*q);model(p,'Lát cắt  ·  bộ thu',264)
        p.tag('Vỏ ống',377,1132,30,I);p.tag('Muối',635,1132,30,O)
    elif k in (2,5,6,10):
        y=921 if k!=5 else 984
        if k==5:
            r=[(275,919),(275,771),(477,771),(477,660),(552,660),(552,771),(779,771),(779,913)]
            tube(p,r,O,t)
            p.tag('Bộ thu',511,595,30,I)
            p.glow(*along(r,sm(t,5,p.at+.35)),98,98,I)
            p.ball(*along(r,sm(t,5,p.at+.35)),23,O)
        for j,x in enumerate([274,777]):
            f=(.84-.66*sm(u,.42,.94)) if k==5 else .46
            z=(1-f if j else f) if k==5 else (.82-.81*min(1,(j+1)*sm(u,.34,.88)) if k==10 else (.62 if j else .5))
            with vector_layer(p.img) as d:
                with d.group(x,y):drum(d,O if j or k==10 else C,0,z,t)
                if k==6:
                    d.rect('122234',x-41,672,74,122)
                    d.rect('ffb590',x-24,727-33*j,45,66+33*j)
            if k==6:p.tag('Còn lỏng',x,924,31,W,q,225,D)
            if k==10:
                p.tag(['Công suất P','Công suất 2P'][j],x,709,38,I,1 if not j else q)
                p.tag(['4 giờ','2 giờ'][j],x,y,40,I,sm(u,.8,.88) if j else sm(u,.24,.36),205,D)
            else:p.tag(['Bồn lạnh','Bồn nóng'][j],x,y+182,34,I,sm(t,.12,1) if k!=2 else q)
        if k==10:
            p.tag('4 giờ ÷ 2 = 2 giờ',517,1147,48,I,sm(u,.73,.88))
            model(p,'Ví dụ  ·  cùng lượng nhiệt, cùng hiệu suất',479)
        else:model(p,'Mô phỏng hai bồn',285)
    elif k==7:
        with vector_layer(p.img) as d:
            with d.group(357,900):
                drum(d,O,0,.8,t)
            d.rect(MET,641,739,157,290,k=1)
            d.rect('172134',651,684,136,65)
            d.rect('c9a55c',672,763,97,231)
            d.rect('69231c/b14218',684,801,73,182)
        for j in range(3):arrow(p,482,820+j*76,557+51*(1-u),820+j*76,I,f=sm(t,7,10),w=5)
        model(p)
        p.tag('Bồn bọc cách nhiệt',357,1116,31,I)
        p.tag('Bình trà',719,1116,31,W)
    else:
        off=108 if k==8 else 0
        with vector_layer(p.img) as d:
            d.rect(MET,off+210,729,416,293)
            d.rect('4d2937/9a3623/ff9b26',off+231,750,165,253)
            d.rect('182b48/1280b5/5cd4ed',off+435,750,169,253)
            for j in range(30):
                d.oval('d0f3ff',off+447+j*51%140,990-(j*87+t*(49+j%17))%232,5+j%7,7+j%7,.84 if k==9 else .31*sm(u,.72,.94))
                d.oval('ffdc8c',off+246+j*51%140,768+(j*87+t*(49+j%17))%222,5,6,.6)
            if k==9:stamp(d,rotor,801,754,.86,1.64*t)
        model(p,'Trao đổi nhiệt',250)
        p.tag('Muối',off+312,703,34,I);p.tag('Nước',off+519,703,34,B)
        for j in range(3):arrow(p,off+350,798+j*76,off+479,798+j*76,I,a=q if k==8 else 1,w=6)
        if k==8:
            p.tag('Vách kim loại',526,1112,36,W,q)
            p.l(525,1023,525,1077,W,4,q)
        else:
            p.flow([(526,780),(526,651),(673,651),(707,703)],B)
            p.flow([(308,1008),(308,1087),(776,1087),(776,982)],C,8,10,.21,q)
            p.ball(*along([(308,958),(308,1087),(776,1087),(776,982)],sm(t,7.7,p.end)),19,O,q)
            p.tag('Về bồn lạnh',761,924,33,I,q)
