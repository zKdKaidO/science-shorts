from .common import play, BG, TAG_TU

SHOTS = [(0, 'flux', 'Đó là từ thông'), (3.01, 'frames', 'Hai ảnh liên tiếp')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
