from .common import play

SHOTS = [(0, 'perdegree', 'Một độ của nước'), (10.733, 'bad60', 'Kiểm tra dự đoán')]

def khung4(img, add, u, D):
    return play(img, u, D, 6, 4, SHOTS)
