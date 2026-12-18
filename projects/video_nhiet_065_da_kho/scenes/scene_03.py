from .common import play

SHOTS = [(0, 'phaseintro', 'Ba vùng trên giản đồ'), (9.273, 'triple', 'Điểm ba')]

def khung3(img, add, u, D):
    return play(img, u, D, 9, 3, SHOTS)
