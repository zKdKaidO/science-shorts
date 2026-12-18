from .common import play, BG, TAG_TU

SHOTS = [(0, 'window', 'Ô cửa một centimét')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
