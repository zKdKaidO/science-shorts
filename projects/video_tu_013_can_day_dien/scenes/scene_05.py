from .common import play, BG, TAG_TU

SHOTS = [(0, 'convert', 'Từ gam ra newton'), (9.41, 'needIL', 'Đo thêm I và L')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
