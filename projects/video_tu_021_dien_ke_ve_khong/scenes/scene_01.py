from .common import play, BG, TAG_TU

SHOTS = [(0, 'hook', 'Không có pin'), (12.47, 'hook_hold', 'Kim về số không')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
