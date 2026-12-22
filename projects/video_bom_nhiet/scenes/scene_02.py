from .scene_01 import *
@directed
def scene(p):
    k,t,q,u=p.k,p.t,p.q,p.u
    bed(p,'09112c/2b4d63/0a1029')
    if (k==1 and t<3.6) or (k==11 and u<.66):
        plate(p,'pump','Minh họa  ·  Southend-on-Sea Borough Council  /  CC0',1550,(.52,.454),.075)
        if k==11:p.tag('Dàn ngoài',485,653,36,B,1,317,D)
        return
    if k==2 or (k==3 and u<.39):
        with vector_layer(p.img) as d:
            stamp(d,cup,0,0)
            d.oval('0d162c',752,1054,153,33,.61)
            f=sm(t,.07,1.95) if k==3 else 0
            x=746-386*f
            y=792-148*sin(pi*f)
            d.rect(M,x-78,y,156,236,k=1)
            d.oval('dce8f3/637087',x,y,78,25)
            d.oval('6c899b',x,y+230,78,16)
            if f>.75:d.rect('52bcdd',x-78,830,156,211,.53*sm(f,.75,.99))
        p.tag('10 °C',344,663,50,Y,1-f)
        p.tag('−5 °C',736,663,50,B,1-f if k==3 else q)
        if k==3:
            arrow(p,211,933,324,933,O,f=sm(t,1.76,2.47))
            p.tag('Nước → kim loại',746,909,38,Y,sm(t,1.76,2.47))
        model(p,'Ví dụ',154)
    elif k in (1,3,4,5,6,8,11):
        wall(p)
        if k==1:
            token(p,297,886,True)
            for j in range(3):token(p,627+95*j,878,False,False)
            label(p,'Ví dụ  ·  chế độ sưởi')
        elif k==6:
            hx(p,False)
            arrow(p,817,871,427,871,O,f=q)
            label(p,'Giả sử  ·  ống vẫn lạnh hơn phòng')
        elif k==8:
            hx(p,True)
            arrow(p,689,888,869,888,Y,f=sm(u,.04,.27))
            for j in range(4):
                p.dot(571,812+(j*43+45*t)%169,8,'ffd381',q)
            label(p,'Ngưng tụ  ·  nhả nhiệt')
        else:
            hx(p,False)
            for j in range(3):arrow(p,109,771+91*j,242,771+91*j,O,a=sm(t,.44,2.66))
            if k in (5,11): 
                for j in range(2):token(p,129+192*sm(t,1+2*j,3+2*j),813+j*122)
            if k==4:
                with vector_layer(p.img) as d:
                    d.oval(D,687,880,159,159)
                    d.oval('2a758e/56c0e7',687,880,151,151)
                    for j in range(18):
                        d.oval('d7f9ff',603+j*41%174,977-(j*31+t*58)%198,4+j%11,6+j%9,q)
                p.l(403,854,524,854,W,4)
                label(p,'Áp suất thấp  ·  sôi ở nhiệt độ thấp' if q>.25 else 'Môi chất trong ống')
            else:label(p,'Không khí → môi chất')
        model(p,'Mô phỏng',182)
    elif k==7:
        f=sm(t,1.6,4.29)
        with vector_layer(p.img) as d:
            d.rect(M,237,707,382,392,k=1)
            d.rect('11263a',265,710,325,369)
            d.rect('925029',266,736+151*f,322,337-151*f,f)
            for j in range(33):
                x=293+j*31%268+16*sin(3*t+j)
                y=773+151*f+(277-151*f)*(.5+.48*cos(j*48+t*(1+f)))
                d.oval('fff4ad',x,y,9,9)
            d.rect(M,396,619,58,101+151*f,k=1)
            d.rect('e9ecee/536b7a',266,709+151*f,323,44)
            d.rect('091524',747,697,73,374)
            d.rect('ff733e',764,947-211*f,39,105+211*f)
        token(p,146+203*f,728,True)
        p.l(687,881,906,881,Y,5)
        p.tag('Phòng',865,841,27,Y)
        p.tag('Nhiệt độ hơi',763,1118,32,Y)
        model(p,'Nén hơi  ·  mô hình',297)
    elif k==9:
        with vector_layer(p.img) as d:
            d.rect(M,58,767,929,232)
            d.rect('ff9752/cc563a',56,791,454,183)
            d.rect('266493/80d5ea',510,791,479,183)
            for j in range(24):
                x=570+(j*111+t*77)%380;y=807+j*23%149
                d.oval('b9efff',x,y,11,10,q)
                d.oval('3381ad',x,y,8,7,q)
            for r in (-1,1):
                d.shape('ebc989/773d2d',(413,875+r*124),(514,875+r*9),(598,875+r*124))
        p.tag('Áp suất cao',245,707,38,Y)
        p.tag('Áp suất thấp',760,707,38,B,q)
        arrow(p,309,880,710,880,W,a=q)
        p.tag('Lỏng',241,1057,34,W);p.tag('Lỏng và hơi',745,1057,34,B,q)
        if u>.61:label(p,'Trở lại dàn ngoài')
        model(p)
    else:
        wall(p)
        for j in range(3):
            a=sm(t,[2.2,3.6,6.51][j],[3.7,5,7.73][j])
            if t<[2.2,3.6,6.51][j]:continue
            token(p,179+j*87+425*a,835-76*sin(a*pi),j==2)
        p.box(517,1059,849,159,D,.93*sm(t,3.5,4.2),27)
        p.tag('2 kWh nhiệt',253,1055,38,O,sm(t,4.23,5),267)
        p.tag('+ 1 kWh điện',510,1055,36,Y,q,248)
        p.tag('= 3 kWh nhiệt',784,1055,36,W,sm(t,9.1,9.95),275)
        model(p,'Ví dụ',168)
