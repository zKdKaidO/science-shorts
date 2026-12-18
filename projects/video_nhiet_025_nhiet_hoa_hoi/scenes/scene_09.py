from .common import play

SHOTS = [(0, 'condense', 'Khi hơi ngưng tụ'), (10.333, 'lid', 'Cẩn thận với hơi nóng')]

def khung9(img, add, u, D):
    return play(img, u, D, 4, 9, SHOTS)
