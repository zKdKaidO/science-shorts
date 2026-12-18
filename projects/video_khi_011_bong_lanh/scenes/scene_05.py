from .common import play, BG

SHOTS = [(0, 'zero', 'Mốc của thang đo')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 8)
