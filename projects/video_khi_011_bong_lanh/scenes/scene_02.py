from .common import play, BG

SHOTS = [(0, 'balloon_skin', 'Vỏ cao su thay đổi'), (10.37, 'hcyl', 'Xilanh đặt ngang')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 8)
