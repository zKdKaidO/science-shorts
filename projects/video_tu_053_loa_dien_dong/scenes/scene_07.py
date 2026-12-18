from .common import play, BG, TAG_TU

SHOTS = [(0, 'heavy', 'Nặng quá, đi xa quá'), (10.35, 'balance', 'Khỏe mà nhẹ')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
