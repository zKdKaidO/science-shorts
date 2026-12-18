from .common import play

SHOTS = [(0, 'wind', 'Yếu tố thứ ba'), (7.433, 'humid', 'Yếu tố thứ tư')]

def khung7(img, add, u, D):
    return play(img, u, D, 8, 7, SHOTS)
