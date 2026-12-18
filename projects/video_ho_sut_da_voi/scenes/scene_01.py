from .common import play

SHOTS = [(0, 'karst0', 'Bãi cỏ hôm qua'), (5.36, 'karst1', 'Một đêm sau')]

def khung1(img, add, u, D):
    return play(img, u, D, 9, 1, SHOTS)
