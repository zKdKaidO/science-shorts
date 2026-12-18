from .common import play

SHOTS = [(0, 'firstlaw', 'Định luật I'), (9.233, 'signwork', 'Quy ước dấu')]

def khung3(img, add, u, D):
    return play(img, u, D, 11, 3, SHOTS)
