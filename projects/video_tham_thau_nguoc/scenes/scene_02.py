from .scene_01 import *
@directed
def scene(p):
    k,t=p.k,p.t
    bed(p,'03101d/0d3050/061225')
    if (k==1 and t<2.22) or (k in (8,11) and t<3.14):
        plate(p,'elprat','El Prat  ·  James Grellier  /  CC BY-SA 3.0',1225,(.51,.56),.59)
        veil(p,666,1127,strength=.83)
    elif k<8:chamber(p)
    elif k in (8,11):pump(p)
    else:amounts(p)
