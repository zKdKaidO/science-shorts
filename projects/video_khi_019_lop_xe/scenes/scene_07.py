from .common import play, BG

SHOTS = [(0, 'wrong', 'Phép nhân sai'), (4.07, 'flex', 'Lốp biến dạng khi lăn')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 8)
