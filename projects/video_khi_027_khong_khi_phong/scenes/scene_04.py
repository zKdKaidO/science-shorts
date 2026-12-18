from .common import play, BG

SHOTS = [(0, 'eqn2', 'pV = nRT'), (8.41, 'nm', 'Từ số mol ra khối lượng')]

def khung4(img, add, u, D):
    return play(img, u, D, BG, 4, SHOTS, 8)
