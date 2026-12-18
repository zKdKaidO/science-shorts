from .common import play

SHOTS = [(0, 'dryblock', 'Khoảng −78,5 °C'), (8.733, 'sublimate', 'Sự thăng hoa')]

def khung6(img, add, u, D):
    return play(img, u, D, 9, 6, SHOTS)
