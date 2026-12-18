from .common import play, BG, TAG_TU

SHOTS = [(0, 'hollow', 'Ống dây rỗng'), (9.77, 'source', 'Giữ dòng ổn định')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
