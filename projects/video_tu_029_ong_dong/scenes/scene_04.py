from .common import play, BG, TAG_TU

SHOTS = [(0, 'repel', 'Đẩy nam châm ra'), (6.95, 'samepole', 'Cực cùng tên')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
