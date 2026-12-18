from .common import play, BG

SHOTS = [(0, 'iso', 'Mô hình đẳng tích'), (5.97, 'hidden', 'Che số cuối')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 8)
