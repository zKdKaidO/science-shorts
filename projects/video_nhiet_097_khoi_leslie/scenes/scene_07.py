from .common import play

SHOTS = [(0, 'sides', 'Màu sơn chưa nói hết'), (8.973, 'eps', 'Cùng bước sóng')]

def khung7(img, add, u, D):
    return play(img, u, D, 13, 7, SHOTS)
