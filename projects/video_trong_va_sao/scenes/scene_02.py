from .scene_01 import *
@directed
def scene(p):
    k,t=p.k,p.t
    bed(p,'0d0d26/1e3146/090c1c')
    if k in (1,2,3,12):players(p)
    elif k==4:
        for j,c in enumerate((O,B)):
            x=np.linspace(88,553,120)
            z=758+238*j+(1 if j==0 else -1)*(x-88)/465*119
            p.path(list(zip(x,z+47*np.sin(.023*(j+1)*x-6*t))),c,6)
            p.tag(('Trống','Sáo')[j],198,(655,1104)[j],46,c)
        u=572+19*sin(t*6)+29*sin(t*11)
        with vector_layer(p.img) as d:
            d.line('d78678',65,(584,704),(u-16,842,u,945,612,1050))
            d.line('ffecd8',11,(584,704),(u-16,842,u,945,612,1050))
        p.tag('Màng nhĩ',797,877,42,W,sm(t,4.5,5.53),301,N)
        model(p,'Sơ đồ',146,587)
    elif k in (5,6):signals(p)
    elif k==7:ear(p)
    elif k in (8,9,10):basilar(p)
    elif k==11:
        with vector_layer(p.img) as d:
            d.line('f8a779',33,(94,839),(918,839))
            for j in range(6):
                x=172+j*135
                d.oval('ffcc87/ef7078/93235d',x,912,59,102)
                d.oval('76355b',x,939,23,31)
                f=sm(t,3.66,4.8)*(.73+.24*sin(t*5+j))
                for m in range(5):
                    z=x+13*m-32;y=772-m*18
                    d.line('88ffe6',9,(z,824),(z+(824-y)*.38*f,y))
                d.line('dd9e4a',9,(x,1006),(x,1146,726,1042,846,1117))
        for j in range(6):
            x=172+j*135
            f=sm(t,7,9)*((.62*t+j*.27)%1)
            a=1-f
            p.dot(a**3*x+3*a*a*f*x+3*a*f*f*726+f**3*846,a**3*1006+3*a*a*f*1146+3*a*f*f*1042+f**3*1117,10,B if j<3 else O,sm(t,7,9))
        p.tag('Tới não →',846,1153,39,W,sm(t,8.5,9.5),265,N)
        model(p,'Tế bào lông · Minh họa',288,606)
