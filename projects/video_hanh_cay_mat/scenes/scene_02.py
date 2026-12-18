from .common import play

SHOTS = [(0, 'onion2', 'Bên trong lát hành'), (9.34, 'onion3', 'Các chất nằm tách biệt')]

def khung2(img, add, u, D):
    return play(img, u, D, 6, 2, SHOTS)
