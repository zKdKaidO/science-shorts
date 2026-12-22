from .art import *
from .scene_04 import cycle_sea

def khung6(img,add,u,D):
    with vector_layer(img) as d:
        if u<6.7:river(d,u,.6-.5*ease(u,2,6),ease(u,1.9,5.8))
        elif u<8.55:glass(d,u,ease(u,6.75,8.2),1-ease(u,7.8,8.3))
        elif u<15.43:cycle_sea(d,u-5)
        else:river(d,u,ease(u,15.55,17.8),.4)
