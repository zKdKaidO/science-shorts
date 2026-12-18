from .common import play

SHOTS = [(0, 'leak', 'Sai số chưa biến mất'), (10.933, 'cwater', 'Nhiệt dung riêng')]

def khung9(img, add, u, D):
    return play(img, u, D, 2, 9, SHOTS)
