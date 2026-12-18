from .common import play

SHOTS = [(0, 'blank', 'Nhiệt kế mất vạch'), (9.373, 'ruler', 'Một chiếc thước có đủ?')]

def khung1(img, add, u, D):
    return play(img, u, D, 7, 1, SHOTS)
