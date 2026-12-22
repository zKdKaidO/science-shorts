from .art import *

def khung1(img,add,u,D):
    with vector_layer(img) as d:
        if 4.87<u<9.65:
            glass(d,u,ease(u,5.4,8.3),ease(u,5,5.38)-ease(u,8,8.4))
        else:river(d,u,0,ease(u,1,4))
