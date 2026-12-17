"""Visual Lab 02 B. Subject data stays entirely outside core."""
from pathlib import Path
from functools import lru_cache
from core.visual import Surface, surface, ribbon, loft, grid, smoothstep, lerp
import numpy as np
from scipy.interpolate import PchipInterpolator
def profile(u):
    xs=[0,.007,.035,.10,.19,.32,.46,.61,.77,.91,1]
    curves=[[.014,.039,.069,.128,.18,.215,.211,.168,.096,.062,.059],
            [-.012,-.037,-.065,-.123,-.178,-.215,-.224,-.183,-.093,-.052,-.053],
            [0,.024,.049,.089,.123,.145,.134,.101,.058,.032,.017]]
    return [PchipInterpolator(xs,c)(u) for c in curves]

# Each fin has two cubic rails from base to tip. The third coordinate is relief.
FINS={
 1: ([(.93,.052,0),(1.10,.11,0),(1.34,.54,0),(1.71,.41,0)],
     [(.94,-.022,0),(1.20,-.044,0),(1.30,.16,0),(1.396,-.012,0)],-.04),
 2: ([(.94,.038,0),(1.14,.04,0),(1.26,.07,0),(1.394,.05,0)],
     [(.93,-.047,0),(1.19,-.17,0),(1.28,-.56,0),(1.67,-.39,0)],-.05),
 3: ([(.28,.19,0),(.39,.42,0),(.54,.415,0),(.82,.30,0)],
     [(.74,.071,0),(.82,.117,0),(.79,.16,0),(.87,.183,0)],-.05),
 4: ([(.61,-.14,0),(.65,-.234,0),(.78,-.31,0),(.94,-.32,0)],
     [(.83,-.062,0),(.87,-.12,0),(.92,-.183,0),(.96,-.20,0)],.02),
 5: ([(.41,-.17,.04),(.43,-.31,.06),(.51,-.41,.07),(.71,-.43,.09)],
     [(.51,-.18,.04),(.60,-.26,.07),(.64,-.30,.08),(.74,-.32,.08)],.024),
 6: ([(.27,-.047,.135),(.37,-.004,.19),(.5,.025,.23),(.61,-.101,.24)],
     [(.28,-.073,.135),(.35,-.22,.19),(.45,-.274,.23),(.56,-.25,.24)],.037)
}

def fronds():
    rng=np.random.default_rng(278)
    u,v,idx=grid(22,6)
    pieces=[]
    for layer in range(3):
        for x in np.linspace(-.15,1.07,7):
            x+=rng.uniform(-.08,.08)
            h=rng.uniform(.18,.42)*(.57+abs(x-.5))*(1-.21*layer)
            if x<.08 or x>.93: h*=1.33
            lean=rng.uniform(-.13,.13)
            # Central stem shares the same deformation field as the leaf bases.
            py=.94*u*h
            px=x+lean*(.94*u)**2+(v-.5)*.005*(1.-.75*u)
            pieces.append(np.dstack([px,py,u*0+layer,u,v]))
            for j in range(17):
                a=j/19
                side=(-1)**j
                size=(1-a*.68)*h
                px=x+lean*(a+.15*u)**2+side*size*.36*u**.67
                py=h*a+size*(.12*u+.20*u**2)
                width=size*.062*np.sin(np.pi*u**.74)**.8*(2*v-1)
                pieces.append(np.dstack([px-side*width,py+width*.6,u*0+layer,u,v]))
    data=np.stack(pieces).astype('f4')
    indices=(idx+np.arange(len(pieces))[:,None,None]*u.size).astype('u4')
    return data,indices

def shot(t,cut,wide,close):
    a,b,start,end=(0,cut,*wide) if t<cut else (cut,5,*close)
    return lerp(start,end,smoothstep((t-a)/(b-a)))


@lru_cache(1)
def resources():
    def src(n):
        return Path(__file__).with_name(n).read_text(encoding="utf8")
    sky=Surface(src("water.frag"))
    leaves=Surface(src("leaf.frag"),src("leaf.vert"),fronds())
    parts=[(i,Surface(src("paint.frag"),src("swim.vert"),
                      ribbon(*FINS[i]) if i else loft(profile,False)))
           for i in (2,1,3,4,5,0,6)]
    return sky,leaves,parts


def draw(img,t):
    sky,leaves,parts=resources()
    surface(img,sky,t=t,style=1,refined=True)
    surface(img,leaves,t=t,style=1)
    camera=tuple(shot(t,2.8,[(.86,.458),(.818,.512)],[(.37,.904),(.47,.792)]))
    for i,obj in parts:
        surface(img,obj,t=t,style=1,kind=i,variant=False,refined=True,camera=camera)
