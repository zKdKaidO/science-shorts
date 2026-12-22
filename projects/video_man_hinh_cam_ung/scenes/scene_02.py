from .scene_01 import *
@directed
def scene(p):
    k,u,q,t=p.k,p.u,p.q,p.t
    bed(p,'0b0b20/2e2857/091228',('245a98',664,947,596,555,.54,3))
    if k in (1,4,7,10,11):
        tap= .89 if k==1 else 8.05
        f=sm(t,p.at-.92,p.at+1.19) if k==7 else sm(u,.61,.8) if k==10 else 0
        nail=k==11 or (k==1 and u<.33)
        if k==1 and not nail:f=sm(t,4.51,5.54)
        a=sm(t,tap-.46,tap)*(1-sm(t,tap+.19,tap+1.48))
        if k==11:a=.78+.22*a-.61*sm(u,.65,.92)
        with vector_layer(p.img) as d:
            stamp(d,glass,0,0)
            if k!=4:
                if k==10:
                    d.shape('d3a778/895547', (392,581),(519,603),(694,834,526,870),(390,876,313,810,392,581))
                    for j in range(10):
                        d.line('ebcf94',4,(375+j*8,685),(364+j*8,834,456+j*9,852),a=.6)
                    d.line(B,15,(482,779),(517,823,478,869),a=f)
                    stamp(d,digit,467,802,.8)
                elif nail:stamp(d,digit,409,803-(1-a)*61,.865,args=(True,))
                else:stamp(d,digit,488,867-(1-f)*61,.91)
            if k in (7,10):
                for j in range(5):
                    x=390-43*j
                    z=894-j*41
                    d.line('bc90fd',4,(x,941),(431,z+40,481,902-37*(j/4)*f),a=.75)
                    d.line('5de1ff',4,(481,902-37*(j/4)*f),(553,z+40,984-x,941),a=1-.67*f)
            if k==4:
                for j in range(6):
                    d.line('d9c5ff',4,(274-j*22,938),(384,592+j*38,618,592+j*38,716+j*22,938),a=.26+.62*sin(3*t)**2)
            if k==7:
                for j in range(4):
                    d.line(V,4,(216+j*42,941),(225+j*40,801,329,754+19*j,450,840),a=f)
            d.oval(Y,489,934,139,127,f*.72,3)
        if k in (1,11):p.tag('Chưa nhận' if f<.7 else 'Đã nhận chạm',509,1150,39,Y,sm(t,.81,1.34),501,D)
        if k==1 and f>.67:
            p.box(758,724,117,117,'3389da',f,23)
            p.dot(783,704,15,Y);p.poly([(713,752),(748,709),(804,752)],W)
        if k==4:
            p.tag('Phát',291,1017,32,V)
            p.tag('Thu',737,1017,32,B)
            p.tag('Cách điện',491,1146,32,W)
        if k==7:p.tag('Vùng thay đổi',527,1151,35,Y,f)
        if k==10:p.tag('Sợi dẫn điện' if f>.55 else 'Găng thường',507,1143,34,Y)
        model(p,'Ví dụ mô phỏng',764)
    elif k==2 or (k==9 and u>.27):
        gesture(p,3.2 if k==2 else p.end*.27)
        model(p,'Mô phỏng',186)
    elif k in (3,5):
        phase=int(t*2)%5 if k==5 else None
        grid(p,506,915,81,phase=phase)
        h=sm(u,.1,.58) if k==3 else 1
        with vector_layer(p.img) as d:
            for j in range(5):d.rect(V,142,909+81*(j-2),727,13,.85*h)
            for i in range(9):d.rect(B,499+81*(i-4),712,14,406,.83*h)
            if k==3:
                y=892-h*169
                d.rect('83ccfc/5d83db',101,y-181,814,362,(.85-.69*h))
                d.line('ecf8ff',4,(101,y+181),(915,y+181),a=.9)
        if k==5:p.tag('Điện dung tương hỗ',522,633,44,Y,q)
        else:p.tag('Hàng phát   ·   Cột thu',512,1165,34,W,q)
        if k==3:model(p,'Lớp cảm ứng  ·  mô phỏng',421)
    elif k==6:
        for j,xc in enumerate([277,734]):
            grid(p,xc,907,45,[(xc,904)] if j and q>.2 else [])
            p.tag('Nền' if not j else 'Khi chạm' if q>.2 else 'So sánh',xc,726,34,W)
        model(p,'Bản đồ minh họa',322)
    else:
        f=sm(t,p.at,p.end-1.05) if k==8 else 0
        centers=[(353+332*f,862+62*sin(f*pi))] if k==8 else [(441,915)]+([(579,813)] if q>.53 else [])
        grid(p,510,881,89,centers)
        p.tag('Vùng thay đổi',528,1163,37,Y)
        model(p,'Bản đồ minh họa',306)
