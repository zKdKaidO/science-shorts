from .common import play, BG, TAG_TU

SHOTS = [(0, 'double', 'Quay gấp đôi'), (12.79, 'final', 'Lúc nên bấm chụp')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
