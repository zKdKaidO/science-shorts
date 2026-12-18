from .common import play

SHOTS = [(0, 'unknown', 'Cốc nước bí ẩn'), (9.973, 'interpol', 'Chú ý vạch số không')]

def khung6(img, add, u, D):
    return play(img, u, D, 7, 6, SHOTS)
