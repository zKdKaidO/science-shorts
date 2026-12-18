from .common import play

SHOTS = [(0, 'balanceice', 'Hai chiều bằng nhau'), (11.193, 'saltions', 'Muối tan trong nước')]

def khung4(img, add, u, D):
    return play(img, u, D, 10, 4, SHOTS)
