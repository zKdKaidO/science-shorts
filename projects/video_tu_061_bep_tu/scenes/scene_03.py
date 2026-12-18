from .common import play, BG, TAG_TU

SHOTS = [(0, 'loops', 'Đường vòng trong đáy'), (4.65, 'eddy', 'Dòng điện xoáy')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 6, TAG_TU)
