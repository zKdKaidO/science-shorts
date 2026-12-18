from .common import play, BG, TAG_TU

SHOTS = [(0, 'area', 'Diện tích nhìn thấy'), (14.15, 'phiplot', 'Đường sóng từ thông')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 7, TAG_TU)
