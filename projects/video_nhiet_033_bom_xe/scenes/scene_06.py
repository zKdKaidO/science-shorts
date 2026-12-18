from .common import play

SHOTS = [(0, 'compress', 'Nén nhanh'), (9.433, 'hotgas', 'Nhiệt độ tăng')]

def khung6(img, add, u, D):
    return play(img, u, D, 5, 6, SHOTS)
