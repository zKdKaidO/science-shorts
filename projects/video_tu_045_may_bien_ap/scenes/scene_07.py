from .common import play, BG, TAG_TU

SHOTS = [(0, 'dc', 'Thử dòng một chiều'), (12.65, 'end', 'Từ thông biến thiên')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 7, TAG_TU)
