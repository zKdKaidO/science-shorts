from .common import play, BG, TAG_TU

SHOTS = [(0, 'rev_hold', 'Hướng theo chiều dòng'), (4.33, 'nocurrent', 'Loại trừ rung tay')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
