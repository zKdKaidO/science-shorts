from .common import play

SHOTS = [(0, 'heater', 'Năng lượng đi đâu?'), (7.653, 'leak', 'Ba nơi nhận năng lượng')]

def khung2(img, add, u, D):
    return play(img, u, D, 2, 2, SHOTS)
