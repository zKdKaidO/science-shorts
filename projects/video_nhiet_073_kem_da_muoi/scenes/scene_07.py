from .common import play

SHOTS = [(0, 'saltcurve', 'Tùy nồng độ muối'), (11.033, 'sweet', 'Sữa có đường')]

def khung7(img, add, u, D):
    return play(img, u, D, 10, 7, SHOTS)
