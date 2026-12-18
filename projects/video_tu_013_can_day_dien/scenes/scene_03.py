from .common import play, BG, TAG_TU

SHOTS = [(0, 'side_up', 'Lực hướng lên'), (2.45, 'lefthand', 'Quy tắc bàn tay trái')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
