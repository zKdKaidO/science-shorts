from .common import play

SHOTS = [(0, 'fold', 'Yếu tố thứ hai'), (6.933, 'spread', 'Diện tích tiếp xúc')]

def khung6(img, add, u, D):
    return play(img, u, D, 8, 6, SHOTS)
