from .common import play

SHOTS = [(0, 'lambda', 'Nhiệt nóng chảy riêng'), (8.413, 'kiloice', 'Tính cho một kilôgam')]

def khung4(img, add, u, D):
    return play(img, u, D, 3, 4, SHOTS)
