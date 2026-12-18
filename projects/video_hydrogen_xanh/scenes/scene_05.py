from .common import play

SHOTS = [(0, 'hydro8', 'Cùng lượng điện'), (9.0, 'hydro9', 'Phần phát thải do điện')]

def khung5(img, add, u, D):
    return play(img, u, D, 8, 5, SHOTS)
