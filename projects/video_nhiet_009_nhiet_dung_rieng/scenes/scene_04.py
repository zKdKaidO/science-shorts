from .common import play

SHOTS = [(0, 'weigh', 'Lượt một'), (10.293, 'heater', 'Giữ công suất ổn định')]

def khung4(img, add, u, D):
    return play(img, u, D, 2, 4, SHOTS)
