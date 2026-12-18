from .common import play

SHOTS = [(0, 'slope1', 'Đo thời gian tăng 4 K'), (10.633, 'eq1', 'Nước và dụng cụ')]

def khung5(img, add, u, D):
    return play(img, u, D, 2, 5, SHOTS)
