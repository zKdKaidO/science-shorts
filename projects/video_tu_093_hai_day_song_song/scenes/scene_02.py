from .common import play, BG, TAG_TU

SHOTS = [(0, 'leftonly', 'Chỉ còn dây trái'), (4.39, 'topview', 'Nhìn từ trên cao')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 7, TAG_TU)
