from .common import play

SHOTS = [(0, 'iceedge', 'Phóng to mặt băng'), (8.553, 'balanceice', 'Cân bằng động')]

def khung3(img, add, u, D):
    return play(img, u, D, 10, 3, SHOTS)
