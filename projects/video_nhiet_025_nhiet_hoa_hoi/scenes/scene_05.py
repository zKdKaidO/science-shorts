from .common import play

SHOTS = [(0, 'rate1', 'Lượt một'), (9.873, 'mass1', 'Khối lượng giảm theo thời gian')]

def khung5(img, add, u, D):
    return play(img, u, D, 4, 5, SHOTS)
