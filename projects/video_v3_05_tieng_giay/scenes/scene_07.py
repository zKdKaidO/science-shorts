from .studio import *
from .contact import rubber,freeform,strips,pane

def khung7(img, add, u, D):
    with vector_layer(img) as d:
        lab(d,u)
        if u<3.62:
            pane(d,531,1132)
            stamp(d,rubber,396+236*ease(u,.26,3.21),1132-109*ease(u,3.06,3.62),s=1.82,r=.22*ease(u,3.06,3.62))
        elif u<16.64:
            split=ease(u,9.10,10.31)
            with d.group(524,964-196*split,s=1-.15*split):
                dark(d,16,71,591,231,.8)
                d.rect("0F799F/182E44",-413,-167,826,343)
                if u<5.59:
                    d.rect("B3F8E0/54D7CC/2199B2",-388,-111,776,222)
                    glow(d,-375+714*ease(u,3.62,5.59),-44,166,256,"FCF4D6",.55)
                else:freeform(d,u)
            if split:
                with d.group(524,1208+375*(1-split),s=.85):
                    dark(d,16,71,591,231,.8)
                    d.rect("AC4325/642332",-413,-184,826,368)
                    strips(d,u,776,5,True)
        else:
            pane(d,544,1044)
            amp=ease(u,17.5,19.16)
            stamp(d,rubber,526+140*sin((u-16.6)*2.),1044,s=1.7,sy=1.26+1.04*amp,args=(True,))
            # Low shear eigenfrequency decreases with rubber thickness at fixed material.
            t=np.linspace(0,1,230)
            d.line(FIRE,6,*np.column_stack((157+730*t,1280+87*np.sin(t*pi)*np.sin(tau*(11-5*amp)*t-u*6))))
