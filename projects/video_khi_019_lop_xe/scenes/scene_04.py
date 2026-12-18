from .common import play, BG

SHOTS = [(0, 'temps', '300 K → 330 K')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 8)
