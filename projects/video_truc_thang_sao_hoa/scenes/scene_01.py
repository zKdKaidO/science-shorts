from .common import play

SHOTS = [(0, 'mars0', 'Chuyến bay đầu tiên'), (8.54, 'mars1', 'Phía dưới là Sao Hỏa')]

def khung1(img, add, u, D):
    return play(img, u, D, 5, 1, SHOTS)
