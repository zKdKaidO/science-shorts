from .common import play

SHOTS = [(0, 'weigh2', 'Lượt hai'), (7.973, 'slope2', 'Cùng khoảng nhiệt độ')]

def khung6(img, add, u, D):
    return play(img, u, D, 2, 6, SHOTS)
