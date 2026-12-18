from .common import play, BG, TAG_TU

SHOTS = [(0, 'rotate', 'Xoay dây song song'), (11.51, 'sinA', 'Góc đặt dây'), (14.21, 'three', 'Ba lần thay đổi')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
