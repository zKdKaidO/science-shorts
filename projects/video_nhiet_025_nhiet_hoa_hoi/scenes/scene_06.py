from .common import play

SHOTS = [(0, 'rate2', 'Lượt hai'), (6.373, 'mass2', 'Đường nào dốc hơn?')]

def khung6(img, add, u, D):
    return play(img, u, D, 4, 6, SHOTS)
