from ..kitchen import *


def khung8(img, add, u, D):
    compare=T(8,"Khi thử")
    reveal=ease(u,compare-.79,compare+.81)
    finale=ease(u,D-3.86,D-.48)
    if u < compare:
        layer(img,0,u)
        blend=ease(u,0.,1.21)-ease(u,4.61,5.69)
        with vector_layer(img) as d:
            for s in (-1,1):
                with d.group(512.+s*245.,488.,s=.628,r=-s*blend*.55):
                    vessel_back(d,0.,0.,u,s<0,1.-blend)
                    vessel_front(d,0.,0.,s<0)
                a=sin(pi*ease(u,.256,4.84))
                d.line("c4edfa" if s>0 else "ffdd9a",21.,(512.+s*137.,555.),(512.+s*30.,659.,512.+s*64.,868.),a=a)
            vessel_back(d,512.,880.,u,False,0.)
            vessel_front(d,512.,880.,False)
            d.oval("ffc966",512.,882.,181.,60.,a=ease(u,1.,2.85)*.39)
        tag(img,"100 °C",270.,377.,39,HEAT)
        tag(img,"30 °C",754.,377.,39,ICE)
        tag(img,"≈ 65 °C",512.,1021.,47,MILK,ease(u,2.39,3.45))
    else:
        x=351.+370.*finale
        rad=159.-19.*finale
        R=183.+30.*reveal+156.*finale
        layer(img,8,u,(x,rad,R,0.),(.14-.32*finale,0.,0.,0.))
        left=ease(u,compare+1.96,compare+2.72)*(1.-ease(u,13.21,13.88))
        right=ease(u,13.29,13.96)*(1.-ease(u,17.31,18.12))
        with vector_layer(img) as d:
            for sign,amp in ((-1.,left),(1.,right)):
                if amp>.02:
                    ay=-83. if sign<0 else 27.
                    by=-112. if sign<0 else -2.
                    xx=519.+sign*x
                    d.line(MILK,5.,(xx,781.+sign*54.+ay),(xx,458.,519.,458.,519.,781.+by),a=amp*.78)
                    ring(d,xx,781.+sign*54.+ay,38.,26.,SUN if sign==1 else ICE,amp)
                    ring(d,519.,781.+by,51.,33.,SUN if sign==1 else ICE,amp)
        tag(img,"100 °C",174.,1034.,37,MILK,1.-finale)
        tag(img,"Luân phiên",519.,1063.,42,SUN,1.-finale)
        tag(img,"65 °C",857.,1034.,37,MILK,1.-finale)
    with vector_layer(img) as d:
        d.rect("0d2832",0.,0.,1080.,1920.,a=1.-abs(2.*reveal-1.))
