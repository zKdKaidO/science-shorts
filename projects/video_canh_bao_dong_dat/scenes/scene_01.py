from .common import play

SHOTS = [(0, 'quake0', 'Lúc điện thoại rung'), (7.74, 'quake1', 'Biết trước động đất?')]

def khung1(img, add, u, D):
    return play(img, u, D, 3, 1, SHOTS)
