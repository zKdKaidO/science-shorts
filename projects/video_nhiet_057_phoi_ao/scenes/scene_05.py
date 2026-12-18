from .common import play

SHOTS = [(0, 'sunshirt', 'Yếu tố thứ nhất'), (9.513, 'fast', 'Nhiệt độ')]

def khung5(img, add, u, D):
    return play(img, u, D, 8, 5, SHOTS)
