from .common import play

SHOTS = [(0, 'onion6', 'Một enzyme khác'), (13.72, 'onion7', 'Theo luồng khí trong bếp')]

def khung4(img, add, u, D):
    return play(img, u, D, 6, 4, SHOTS)
