from .common import play, BG, TAG_TU

SHOTS = [(0, 'note', 'Nốt La'), (5.17, 'vowel', 'Chữ a cùng độ cao')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
