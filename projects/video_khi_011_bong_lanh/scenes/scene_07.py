from .common import play, BG

SHOTS = [(0, 'charles_c', 'Thể tích theo °C'), (7.53, 'charles_k', 'Thể tích theo K')]

def khung7(img, add, u, D):
    return play(img, u, D, BG, 7, SHOTS, 8)
