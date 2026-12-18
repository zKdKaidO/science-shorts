from .common import play

SHOTS = [(0, 'mars2', 'Cùng khối lượng'), (10.86, 'mars3', 'Trọng lực nhỏ hơn')]

def khung2(img, add, u, D):
    return play(img, u, D, 5, 2, SHOTS)
