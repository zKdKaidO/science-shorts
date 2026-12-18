from .common import play, BG, TAG_TU

SHOTS = [(0, 'chain', 'Từ micro tới anten'), (12.19, 'antenna', 'Anten phát')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
