from .helpers_a import (
    E,
    PD1,
    bag,
    cap,
    city,
    cos,
    dots,
    grain,
    halo,
    ink,
    jeans,
    mint,
    np,
    outlet,
    put,
    red,
    sea,
    sin,
    snow,
    sun,
    tag,
    tau,
    vector_layer,
    word,
)


def khung1(img,add,u,D):
    sea(img,u,.43)
    cut=E(u,6.92,7.62)
    with vector_layer(img) as d:
        if cut<1:
            with d.group(540,850-1780*cut,s=1.001+.06*(1-E(u,0,2)),anchor=(540,850)):
                put(d,city,0,0)
                for i in range(5):
                    a=1-E(u,2.39+.19*i,2.5+.19*i)
                    for j in range(5):d.rect('fff598/ffb442',34+i*212+j*31,717,26,110,a)
                    halo(d,105+212*i,767,195,'ffc663',.51*a)
                j=np.arange(51)
                dots(d,'d8f7e0',(j*103+32*u)%1320-100,917+(j*79)%286,22+16*np.sin(j+u),.49,2.4)
                if u<4.18:
                    with d.group(540,1058,r=-.11+.17*E(u,2.26,2.55),s=1-E(u,3.8,4.18)):
                        d.oval(ink,0,0,125)
                        d.shape(sun,(1,-96),(-70,13),(-7,13),(-32,100),(70,-22),(11,-22),(36,-96))
                        z=E(u,2.38,2.57)
                        d.line(red,25,(-85,-85),(-85+170*z,-85+170*z),a=z)
                else:
                    put(d,jeans,250,1051,.71*E(u,4.18,4.54),-.13)
                    put(d,bag,725,1055,.44*E(u,5.52,5.92),.1)
        if cut:
            with d.group(0,1870*(1-cut)):
                outlet(d,u)
                h=E(u,10.28,11.18)
                if h:
                    d.rect(ink,0,0,1080,1920,.72*h)
                    with d.group(540,775+22*sin(u*3),s=h):
                        halo(d,0,0,478,sun,.58)
                        d.oval(sun,0,0,249)
                        d.oval('254863/0e213a',0,0,238)
                        for i in range(13):
                            put(d,grain,190*cos(i*tau/13+u*.4),190*sin(i*tau/13+u*.4),.53,i+u)
    tag(img,'TÂN VĨNH LỘC    /    TP.HCM',540,307,673,snow,1-E(u,6.68,6.92),42)
    for x,s,t in [(416,'× 3',4.18),(879,'× 2',5.52)]:word(img,s,x,1050,69,sun,E(u,t,t+.4)*(1-E(u,6.7,6.92)))
    h=E(u,10.28,11.18)
    word(img,'?',540,775+22*sin(u*3),244,snow,h)
    tag(img,'Minh họa cơ chế',540,307,402,mint,cut)
    cap(img,u,PD1)
