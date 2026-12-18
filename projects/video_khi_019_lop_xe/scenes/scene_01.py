from .common import play, BG

SHOTS = [(0, 'tires', 'Áp suất bốn lốp'), (3.51, 'tires_up', 'Sau chặng dài')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 8)
