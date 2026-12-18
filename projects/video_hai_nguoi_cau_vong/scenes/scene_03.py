from .common import play

SHOTS = [(0, 'rain4', 'Vì sao tách màu?'), (9.58, 'rain5', 'Góc nhìn tới màu đỏ')]

def khung3(img, add, u, D):
    return play(img, u, D, 10, 3, SHOTS)
