from .common import play, BG, TAG_TU

SHOTS = [(0, 'cut', 'Bên trong chiếc loa'), (8.43, 'gap', 'Khe nam châm')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
