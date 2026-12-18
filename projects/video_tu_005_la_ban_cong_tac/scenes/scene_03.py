from .common import play, BG, TAG_TU

SHOTS = [(0, 'guess', 'Quay tiếp hay ngược?'), (6.61, 'reverse', 'Đổi chiều dòng điện')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 7, TAG_TU)
