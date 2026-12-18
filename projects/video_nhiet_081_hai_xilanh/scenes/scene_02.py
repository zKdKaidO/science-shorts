from .common import play

SHOTS = [(0, 'heatpair', 'Cùng nhận 100 J'), (7.653, 'compare', 'Bình A nóng lên nhiều hơn')]

def khung2(img, add, u, D):
    return play(img, u, D, 11, 2, SHOTS)
