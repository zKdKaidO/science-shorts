from .common import play, BG, TAG_TU

SHOTS = [(0, 'lift', 'Dưới tấm kính'), (6.61, 'coilcur', 'Dòng đổi chiều nhanh'), (17.65, 'slowB', 'Từ trường qua kính')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 6, TAG_TU)
