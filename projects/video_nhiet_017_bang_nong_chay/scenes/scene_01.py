from .common import play

SHOTS = [(0, 'funnel', 'Nước đá ở 0 °C'), (9.493, 'drip', 'Điện vẫn chạy')]

def khung1(img, add, u, D):
    return play(img, u, D, 3, 1, SHOTS)
