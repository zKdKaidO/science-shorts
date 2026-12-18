from .common import play, BG, TAG_TU

SHOTS = [(0, 'thermal', 'Camera nhiệt'), (9.83, 'nohand', 'Đừng chạm tay')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 6, TAG_TU)
