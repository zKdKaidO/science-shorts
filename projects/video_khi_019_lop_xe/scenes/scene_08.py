from .common import play, BG

SHOTS = [(0, 'zeroline', 'Vạch số không')]

def khung8(img, add, u, D):
    return play(img, u, D, BG, 8, SHOTS, 8)
