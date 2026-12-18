from .common import play, BG

SHOTS = [(0, 'pv', 'Tích p × V'), (10.35, 'curve', 'p theo V'), (13.75, 'line', 'p theo 1/V')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 8)
