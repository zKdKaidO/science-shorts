from .common import play

SHOTS = [(0, 'budget', 'Theo dõi 100 J'), (7.953, 'lock', 'Bình A đẳng tích')]

def khung4(img, add, u, D):
    return play(img, u, D, 11, 4, SHOTS)
