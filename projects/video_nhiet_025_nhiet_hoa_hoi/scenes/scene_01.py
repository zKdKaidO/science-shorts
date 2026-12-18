from .common import play

SHOTS = [(0, 'boil', 'Nước đang sôi'), (9.513, 'hotboil', 'Tăng công suất')]

def khung1(img, add, u, D):
    return play(img, u, D, 4, 1, SHOTS)
