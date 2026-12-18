from .common import play, BG, TAG_TU

SHOTS = [(0, 'eplot', 'Đồ thị điện áp'), (12.53, 'eplot2', 'Đỉnh ngược dấu')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
