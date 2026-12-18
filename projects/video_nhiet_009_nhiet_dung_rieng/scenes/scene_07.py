from .common import play

SHOTS = [(0, 'cancelc', 'Lấy lượt hai trừ lượt một')]

def khung7(img, add, u, D):
    return play(img, u, D, 2, 7, SHOTS)
