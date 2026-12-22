from .scene_01 import *
@directed
def scene(p):
    k,t=p.k,p.t
    if k in (1,11) and (k==1 or t<6.29):
        bed(p,'101527/123955/08152b')
        q=sm(t,4.94,6.27) if k==1 else sm(t,1.54,2.65)
        for j in range(2):
            plate(p,('ice','ice2')[j],'',1080,a=q if j else 1,lock=True,y=848)
        veil(p,629,1077,strength=.97)
        p.tag('Columbia  ·  Alaska',340,630,39,W,1,480,N)
        p.tag('2011' if q>.48 else '1986',796,630,69,G,1,266,N)
        arrow(p,293,1083,537,1081,R,sm(t,.97,2.65),1-.6*q)
        arrow(p,266,889,513,857,R,q)
        if k==11:
            p.dot(640,892,32,G,1,6)
        p.tag('Landsat 5  ·  NASA EO / USGS  ·  Màu giả',498,1163,26,W,1,885,N)
    elif k in (3,4,5,9):table(p)
    else:ice(p)
