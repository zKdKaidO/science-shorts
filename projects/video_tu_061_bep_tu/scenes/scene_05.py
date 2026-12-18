from .common import play, BG, TAG_TU

SHOTS = [(0, 'pots3', 'Đáy nồi quyết định')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 6, TAG_TU)
