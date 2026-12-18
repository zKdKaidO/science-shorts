from .common import play

SHOTS = [(0, 'ac', 'Cân bằng nhiệt với C'), (7.853, 'bc', 'Cùng trạng thái nhiệt của C')]

def khung3(img, add, u, D):
    return play(img, u, D, 12, 3, SHOTS)
