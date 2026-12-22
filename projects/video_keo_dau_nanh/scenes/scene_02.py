from .scene_01 import *
@directed
def scene(p):
    t,k=p.t,p.k
    bed(p,'110f22/4c3031/191124')
    if k==1 and t<3.92 or k==5 and t<10.89 or k==11 and 1.38<t<5.01:
        plate(p,'byssus','jkirkhart35  ·  CC BY 2.0  /  Wikimedia Commons',1385 if k!=5 else 1564,(.54,.55),.18)
        veil(p,706,1076,dark='130d1b',strength=.86)
    elif k==1 and t<10.56 or k==2 and t<2.15:
        plate(p,'ply','Ván minh họa  ·  Mendaliv  /  PD',2620,(.45,.5),.18)
        if k==1:arrow(p,681,603,544,799,Y,sm(t,5.92,7.94))
    elif k==2:panel(p)
    elif k in (3,4) and not (k==4 and t<3.17):
        f=sm(t,p.at-.85,p.at+.12)
        with vector_layer(p.img) as d:
            for j in (-1,1):
                x=527+212*j
                y=906+(42*f if k==4 and j==1 else 0)
                stamp(d,wood,x,804-(42*f if k==4 and j==1 else 0),.54,sy=.88)
                d.rect('cf8d3a/fff2a3',x-194,y-61,388,21)
                stamp(d,wood,x,y,.54,sy=.87)
                if k==4 and j==1 or k==3 and t>9.1:stamp(d,drop,x,666+159*f,.64,a=1-.73*f)
        if k==3:
            if t<8.8:
                p.tag('Formaldehyde',522,688,62,Y,sm(t,1,1.89)*(1-sm(t,6.1,8.61)))
                for n in range(16):
                    a=((t*.29+n*.477)%1)
                    p.dot(184+n*46,842-164*a,5,Y,(1-a)*(1-sm(t,5,7)))
            else:p.tag('Thử ẩm',525,1063,45,L)
        else:
            p.tag('Khô',313,1055,49,Y)
            p.tag('Gặp nước',740,1055,49,L,p.q)
        model(p,'Minh họa',176)
    elif k==5 or k==6 and t<8.85:rock(p)
    elif k==7 and t>5.22 or k==8 or k==11 and 5.01<=t<10.44:strands(p)
    elif k in (9,10):fracture(p)
    elif k==11 and t<1.39:cabinet(p)
    else:seeds(p);model(p,'Đậu nành · Minh họa',262)
    if k==6:p.tag('Protein',626,703,62,Y,sm(t,.55,1.39),468,N)
    if k==7 and t<=5.22:
        with vector_layer(p.img) as d:
            a=sm(t,1,2)
            d.oval('d29456/633721',530,983,373,141,a)
            d.oval('fff6df/eabf73',530,939,377,129,a)
            i=np.arange(310);j=(i*2.4)
            dots(d,'ba8348',530+np.sqrt(i)*20*np.cos(j),941+np.sqrt(i)*6.65*np.sin(j),3,a*.56)
        p.tag('Bột đậu',526,944,54,N,sm(t,1.88,2.33))
