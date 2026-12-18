from .common import play

SHOTS = [(0, 'sat6', 'Ai xoay chiếc đĩa?'), (17.82, 'sat7', 'Một năm trên Sao Thổ')]

def khung4(img, add, u, D):
    return play(img, u, D, 1, 4, SHOTS)
