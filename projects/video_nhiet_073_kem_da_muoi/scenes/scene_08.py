from .common import play

SHOTS = [(0, 'creamshake', 'Tản đều nhiệt'), (9.653, 'icecream', 'Những tinh thể nhỏ')]

def khung8(img, add, u, D):
    return play(img, u, D, 10, 8, SHOTS)
