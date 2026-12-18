from .common import play, BG, TAG_TU

SHOTS = [(0, 'paint', 'Sơn mặt cam'), (5.37, 'camview', 'Camera dọc đường sức')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
