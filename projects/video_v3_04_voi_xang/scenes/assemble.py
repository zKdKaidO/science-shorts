"""Shot-specific staging. The controls move on the recorded word onsets, in seconds."""
from .motion import *

def vehicle(d,iscar):
    if iscar:
        casing(d,((-185,23),(-187,-14,-172,-34,-128,-38),(-95,-44),(-38,-95,-19,-96,51,-91),
               (80,-82,102,-51,111,-45),(149,-41,171,-30,174,-4),
               (184,12,169,31,145,32),(-148,32)), 'ffbb83/ee5733/b31d24',5)
        casing(d,((-78,-45),(-22,-83,0,-81,11,-81),(12,-46)), '88d8f3/0d354d',4)
        casing(d,((21,-81),(66,-80,73,-63,94,-45),(22,-46)), '88d8f3/173f56',4)
        d.line('f79850',4,(-129,-29),(104,-31),(155,-18))
        d.rect('ffdb8d',-181,-18,23,11)
        d.rect('a31727',148,-22,22,10)
        d.rect('a21c29',-159,20,317,9)
        for x in [-13,73]:d.rect('8d2530',x,-23,17,5)
        d.line('902134',3,(16,-32),(16,18))
        wheels=[-110,107]
    else:
        d.line('99c5d1',16,(-112,22),(-74,-75),(-45,-89))
        d.line('59798c',11,(-65,-87),(-20,-87))
        d.oval('a2d5de/1e3855',-77,-46,20,19)
        d.rect('ffedc4',-92,-58,12,30)
        d.line('657f92',15,(109,17),(59,13),(11,-14))
        casing(d,((-74,-46),(-52,-39),(-40,-1,-39,-2,8,-2),(33,-39),(122,-49),(135,-26),
                  (75,-7),(66,18),(-41,20)),RED,5)
        casing(d,((17,-42),(116,-57),(129,-57,132,-50,132,-46),(14,-27)), '7493a1/172e44',4)
        d.oval('345572/132533',22,4,27,20)
        d.line('fdc986',4,(52,-29),(111,-40))
        d.line('a0bdc3',6,(-19,17),(54,17))
        wheels=[-106,104]
    for x in wheels:
        d.oval('071420',x,23,39)
        d.oval(CHROME,x,23,29)
        d.oval('0f2635',x,23,25)
        for i in range(4):
            v=23*cos(i*pi/4);h=23*sin(i*pi/4)
            d.line('abc6cd',4,(x-v,23-h),(x+v,23+h))
        d.oval(CHROME,x,23,10)
        d.oval('142a3c',x,23,6)
    d.line('517686',2,(-200,63),(192,63),a=.6)

def finger(d):
    # The thumb and fingers remain on the same grips while the support slips.
    casing(d,((931,343),(873,290),(778,229),(734,188),(704,155,679,171,686,194),
            (701,235,720,260,747,292),(780,382),(814,444),(908,488),(983,411)), 'ffd6ae/e99471/aa5553',4)
    with d.group(712,192,r=-.79):
        d.oval('f5c49b',0,0,21,30)
        d.oval('ffedd8',1,-6,17,20,.88)
        d.line('b96244',2,(-12,32),(-1,35,16,30))
    for i in range(4):
        x=789+32*i;y=456+8*i
        casing(d,((x-12,y-57),(x-15,y-71,x-42,y-75,x-44,y-46),
               (x-48,y+19),(x-41,y+53,x+6,y+47,x+14,y+19),(x+22,y-4)), 'ffe1b9/f5a576/c15c47',3)
        d.line('c36655',2,(x-35,y-7),(x-19,y-1),(x-9,y-5))
        d.oval('ffdbc0',x-28,y-47,11,16,.83)
    casing(d,((886,490),(984,376),(1030,404),(929,537)), '4f7689/243d59/192d43',5)
    d.line('88b2c2',5,(917,509),(1002,407))
    d.shape('19354a/284f66',(931,530),(1026,403),(1184,489),(1109,679))

def cam(u,keys):
    for a,b in zip(keys,keys[1:]):
        if u < b[0]:
            p=ramp(u,a[0],b[0])
            return tuple(x+(y-x)*p for x,y in zip(a[1:],b[1:]))
    return keys[-1][1:]

def apparatus(d,u,cover=0.,lift=1.,drop=0.,lock=1.,release=0.,signal=1.,vac=0.,
             membrane=0.,tube=1.,neck=1.,branch=1.,box=1.,mem=0.,chassis=1.,mark=0.,
             hand=0,lever=1.,spring=1.,fuel=True,level=None,gas=1.,spot=0.,force=0.,
             showhole=1.,watermark=0.,gauge=0.,fuel_phase=None):
    if level is not None:
        stamp(d,tank,0,0,args=(0,510))
    if chassis>0:
        stamp(d,hose,0,0,a=chassis)
        stamp(d,spout,0,0,a=chassis)
    stamp(d,housing,0,0)
    # Only the trigger and the suspension are visible through the opaque exterior.
    if cover<.999:
        stamp(d,inlet,0,0)
        stamp(d,pipe,0,0)
        venturi(d,neck)
        if tube>.001:
            stamp(d,lines_air,0,0,a=tube)
        if gas>.01:
            stream(d,AIR,u,TEAL,183,4.2,tube*gas,26)
        if box>.001:
            with d.group(0,(1-box)*-128):
                pneumatic(d,u,mem,branch,lock,release,vac,force)
        if fuel:
            ft=u if fuel_phase is None else fuel_phase
            stream(d,GOLD,ft,'fff8b2',187,4.5,1.,36,neck)
            stream(d,INTAKE,ft,'ffefad',182,5.,1.,36)
    op=control(d,u,lift,drop,lever,0,mark,lock,release,spring)
    if cover>.001:
        stamp(d,hood,0,0,a=cover)
    if hand>.001:
        stamp(d,finger,(1-hand)*131,(1-hand)*114,a=hand)
    if level is not None:
        outlet_flow(d,u,op)
    if showhole>.001:
        stamp(d,port,0,0,a=showhole)
    if level is not None:
        fluid(d,u,level)
    if spot>.001:callout(d,u,120,507,20,TEAL,spot)
    if gauge>.001:callout(d,u,541,244,42,'fcda68',gauge)

def opening(d,u,D):
    # First release at the spoken click, then repeat for a larger vehicle.
    switch=ramp(u,6.76,7.61)
    switch2=ramp(u,12.06,13.39)
    xp,yp,z=cam(u,[(0,442,315,.96),(4.8,394,331,1.1),(6,394,331,1.1),
                    (7.67,476,335,.97),(11.37,457,336,1.05),(13.51,475,295,.96),(D,571,283,1.39)])
    with d.group(525,1036-76*switch2,s=z,anchor=(xp,yp)):
        level=565-61*ramp(u,0,5.10)+61*switch-61*ramp(u,7.62,11.61)
        drop=band(u,4.91,5.08,6.76,7.51)+ramp(u,11.48,11.73)
        apparatus(d,u,cover=1-ramp(u,13.23,16.11),drop=drop,level=level if switch2<.93 else None,
                  hand=1-switch2,spot=band(u,3.6,4.3,6.12,6.62)+band(u,9.36,10.37,12.06,12.69),
                  lock=0,box=0,tube=0,gas=0,fuel=False)
    stamp(d,vehicle,206-switch*450,707,.68,args=(False,),a=1-switch)
    stamp(d,vehicle,217+400*(1-switch),690,.85,args=(True,),a=switch*(1-switch2))

def lift_test(d,u,D):
    x,y,z=cam(u,[(0,647,194,2.2),(3.4,647,193,2.65),(5.75,635,303,1.47),
                 (7.9,617,304,1.54),(11.3,651,257,1.84),(D,638,272,1.55)])
    grip=ramp(u,8.22,9.62)
    with d.group(514,699,s=z,anchor=(x,y)):
        apparatus(d,u,lift=grip,box=0,tube=0,neck=0,lock=0,gas=0,
                  lever=ramp(u,4.55,5.94),spring=ramp(u,2.18,3.3),chassis=.96,
                  mark=band(u,6.51,7.4,8.55,9.),fuel=grip>.43)
        arrow(d,787,563,59,-1,'ffdda5',band(u,7.81,8.4,9.73,10.2))
        callout(d,u,647,196,56,ORANGE,band(u,.64,1.04,2.18,2.63))
        callout(d,u,648,143,56,TEAL,band(u,2.7,3.14,4.11,4.5))

def pivot(d,u,D):
    x,y,z=cam(u,[(0,606,337,1.72),(3,617,343,1.89),(5.65,619,341,1.88),
                 (7.58,640,311,1.98),(9.6,641,255,2.05),(11.33,474,347,2.2),
                 (14.4,478,346,2.03),(16.2,453,326,1.04)])
    drop=band(u,1.34,2.53,2.8,3.85)+band(u,6.36,7.86,9.76,10.98)+ramp(u,13.79,14.54)
    lk=ramp(u,10.84,11.55)
    with d.group(514,662,s=z,anchor=(x,y)):
        apparatus(d,u,drop=drop,box=0,lock=lk,release=ramp(u,13.41,13.80),tube=0,neck=0,gas=0,
                  mark=band(u,0,.38,7.94,8.21),spot=ramp(u,15.3,16.2),fuel=drop<.9)
        callout(d,u,647,450,34,ORANGE,band(u,5.7,6.19,7.76,8.15))
        callout(d,u,647,204,48,'ffb443',band(u,8.21,8.74,9.95,10.3))
        callout(d,u,462,343,32,'ffdb63',band(u,11.,11.49,14.24,14.65))

def sensor(d,u,D):
    x,y,z=cam(u,[(0,195,445,1.94),(2.42,126,489,3.87),(4.3,123,490,3.56),
                 (7.8,347,347,1.41),(9,347,347,1.52),(11.33,140,460,2.89),
                 (13.8,136,467,3.05),(D,310,340,1.52)])
    lead=ramp(u,4.83,6.65)
    level=552-59*band(u,10.8,12.46,13.72,15.49)
    with d.group(530,1009,s=z,anchor=(x,y)):
        apparatus(d,u,level=level,cover=1-lead,lock=0,box=0,tube=lead,neck=0,gas=0,fuel=False,
                  drop=1.,spot=band(u,1.1,2.,4.53,5.08)+band(u,9.3,9.97,13.49,13.94))
        callout(d,u,365,161,28,TEAL,ramp(u,15.53,16.92))

def speed(d,u,D):
    x,y,z=cam(u,[(0,610,226,2.35),(3.45,543,246,3.82),(7.1,535,248,4.01),
                 (10,528,229,3.67),(13,444,199,1.81),(D,340,325,1.36)])
    neck=ramp(u,2.6,3.74)
    with d.group(521,689,s=z,anchor=(x,y)):
        apparatus(d,u,box=0,lock=0,neck=neck,tube=ramp(u,10.91,12.1),gas=ramp(u,13.65,14.4),
                  spot=band(u,14.6,15.1,15.93,16.5),gauge=band(u,9.,9.84,10.97,11.7))
        if 4.3<u<10.65:
            progress=band(u,4.3,4.68,9.55,10.65)
            for x0,speedline in ((430,22),(548,44),(602,22)):
                d.line("fff4a0",2,(x0,246),(x0-speedline,246),a=progress)
                d.shape("fff4a0",(x0-speedline,241),(x0-speedline-7,246),(x0-speedline,251),a=progress)
        for x0 in (484,542,596):
            arrow(d,x0,180,26,1,'fff39e',band(u,3.83,4.61,6.8,7.53))
            arrow(d,x0,318,26,-1,'fff39e',band(u,3.83,4.61,6.8,7.53))

def membrane(d,u,D):
    x,y,z=cam(u,[(0,441,106,3.25),(2.14,447,110,3.71),(5.,465,146,2.26),(7.4,345,321,1.33),
              (9.8,396,258,1.42),(11.4,446,117,3.3),(13.75,442,110,3.23),(D,338,273,1.29)])
    with d.group(522,1005,s=z,anchor=(x,y)):
        apparatus(d,u,box=.08+.92*ramp(u,0,1.45),lock=0,branch=ramp(u,3.59,4.73),
                  mem=.08*ramp(u,4.6,5.4),vac=.16*ramp(u,4.6,5.4),level=552-40*ramp(u,13.9,D),
                  force=band(u,9.9,11.28,13.59,14.2),spot=band(u,6.42,6.91,8.1,9.16))
        callout(d,u,444,112,39,'ffdd79',band(u,1.36,2.16,3.11,3.48))

def chain(d,u,D):
    x,y,z=cam(u,[(0,148,473,2.65),(1.68,173,439,2.23),(3.41,445,130,2.38),
                  (6.,444,106,3.42),(8.53,444,115,3.16),(10.,459,229,1.96),
                  (11.54,551,268,1.41),(14.1,551,261,1.48),(15.49,584,250,1.55),(D,469,330,.98)])
    wet=ramp(u,.14,1.32)
    decrease=ramp(u,2.28,7.11)
    # Replay the diaphragm displacement once when the lever is attached.
    rising=.1+.9*(band(u,7.72,8.66,9.,9.91)+ramp(u,12.26,13.09))
    pulling=ramp(u,13.11,13.95)
    drop=ramp(u,14.28,15.67)
    with d.group(523,690,s=z,anchor=(x,y)):
        apparatus(d,u,mem=rising,lock=ramp(u,9.28,10.2),vac=decrease,force=band(u,4.4,5.9,8.92,9.6),
                  level=515-21*wet,release=pulling,drop=drop,gas=1-wet,spot=band(u,-1,0,1.5,2.7),
                  fuel=drop<.94)
        for x0,y0,start,stop in [(449,104,12.22,13.56),(483,343,13.25,14.35),
                                  (432,385+82*drop,14.23,15.58),(647,214,15.53,16.8)]:
            callout(d,u,x0,y0,31,'ffda7d',band(u,start-.1,start+.19,stop-.18,stop))

def comparison(d,u,D):
    together=ramp(u,10.93,12.55)
    for j in (0,1):
        mount_y=(791 if j==0 else 1210)
        level=565-59*ramp(u,2.72+2.56*j,7.65+2.62*j)
        stop=ramp(u,7.27+2.62*j,7.63+2.62*j)
        zz=.58+together*.46 if not j else .61
        if j and together>.999:continue
        dx=588-66*together if not j else 591+1270*together
        dy=mount_y+(214*together if not j else 8*sin(u))
        stamp(d,vehicle,172-460*together,mount_y-110,.58 if not j else .78,
              a=1-together,args=(bool(j),))
        with d.group(dx,dy,s=zz,anchor=(418,312)):
            apparatus(d,u,level=level if together<.98 else None,
                      cover=1.,fuel=False,drop=stop,spot=band(u,6.25,8.08,10.91,11.53)+ramp(u,13,14.5))

SCENES=(opening,lift_test,pivot,sensor,speed,membrane,chain,comparison)
def caption_scrim(d,top):
    # Dark gradient only in the narration band, clear edges on the mechanical drawing.
    for j in range(28):
        center = 440 if top else 1343
        y=center+(j-14)*19
        d.rect('05131f',0,y,1080,19.35,a=.54*(1-abs((j-13.5)/14)**2)**2)

def draw(k,img,add,u,D):
    with vector_layer(img) as pen:
        stamp(pen,backdrop,0,0)
        SCENES[k-1](pen,u,D)
        if k in (2,3,4,5,7): stamp(pen,caption_scrim,0,0,args=(k==4,))
