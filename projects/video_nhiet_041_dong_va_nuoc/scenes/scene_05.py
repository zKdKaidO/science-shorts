from .common import play

SHOTS = [(0, 'bad60', 'Nước cần nhiều hơn'), (9.573, 'balance', 'Bảo toàn năng lượng')]

def khung5(img, add, u, D):
    return play(img, u, D, 6, 5, SHOTS)
