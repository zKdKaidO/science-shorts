from .common import play

SHOTS = [(0, 'subice', 'Trừ phần tan tự nhiên'), (10.793, 'lcalc', 'Đổi gam sang kilôgam')]

def khung7(img, add, u, D):
    return play(img, u, D, 3, 7, SHOTS)
