from .common import play, BG

SHOTS = [(0, 'guess', 'Gấp đôi hay hơn?')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 8)
