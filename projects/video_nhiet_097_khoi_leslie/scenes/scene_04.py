from .common import play

SHOTS = [(0, 'eps', 'Độ phát xạ'), (8.993, 'black', 'Mặt sơn đen nhám')]

def khung4(img, add, u, D):
    return play(img, u, D, 13, 4, SHOTS)
