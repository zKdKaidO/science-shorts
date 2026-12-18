from .common import play

SHOTS = [(0, 'compress', 'Khí nhận công'), (8.813, 'expand', 'Khí thực hiện công')]

def khung4(img, add, u, D):
    return play(img, u, D, 5, 4, SHOTS)
