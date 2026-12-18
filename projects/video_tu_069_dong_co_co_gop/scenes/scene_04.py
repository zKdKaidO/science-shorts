from .common import play, BG, TAG_TU

SHOTS = [(0, 'dead', 'Vị trí chết'), (5.81, 'extend', 'Kéo dài đường lực')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
