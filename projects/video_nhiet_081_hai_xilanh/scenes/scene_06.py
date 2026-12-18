from .common import play

SHOTS = [(0, 'freegas', 'Bình B đẳng áp'), (6.333, 'work', 'Nâng piston lên cao')]

def khung6(img, add, u, D):
    return play(img, u, D, 11, 6, SHOTS)
