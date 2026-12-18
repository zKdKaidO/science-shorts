from .common import play, BG

SHOTS = [(0, 'mol', 'Một mol'), (7.19, 'air', 'Thành phần không khí'), (18.21, 'kg70', 'Gần 70 kg')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 8)
