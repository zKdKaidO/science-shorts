from .common import play, BG, TAG_TU

SHOTS = [(0, 'quarter', 'Thu thành một vạch'), (7.29, 'normal', 'Mũi tên pháp tuyến')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
