from .common import play

SHOTS = [(0, 'lvalue', 'Giá trị gần đúng'), (6.893, 'equivalent', 'Cũng lượng nhiệt đó')]

def khung8(img, add, u, D):
    return play(img, u, D, 3, 8, SHOTS)
