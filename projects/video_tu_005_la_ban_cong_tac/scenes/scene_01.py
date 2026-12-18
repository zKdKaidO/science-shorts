from .common import play, BG, TAG_TU

SHOTS = [(0, 'desk', 'Kim la bàn trên bàn'), (10.69, 'press', 'Bấm công tắc')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 7, TAG_TU)
