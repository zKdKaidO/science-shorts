from .common import play, BG, TAG_TU

SHOTS = [(0, 'stove', 'Mặt bếp kính'), (5.51, 'potA', 'Nồi phù hợp'), (9.45, 'potB', 'Nồi khác cùng cỡ')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 6, TAG_TU)
