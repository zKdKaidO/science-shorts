from .common import play, BG

SHOTS = [(0, 'dims', '4 m × 5 m × 3 m'), (12.01, 'vol60', '60 m³ khí')]

def khung2(img, add, u, D):
    return play(img, u, D, BG, 2, SHOTS, 8)
