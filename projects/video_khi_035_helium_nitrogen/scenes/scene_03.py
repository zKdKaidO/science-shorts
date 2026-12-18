from .common import play, BG

SHOTS = [(0, 'crowd', 'Đo rất nhiều hạt'), (9.05, 'hist', 'Hai phân bố tốc độ')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 8)
