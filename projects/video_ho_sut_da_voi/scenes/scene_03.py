from .common import play

SHOTS = [(0, 'karst4', 'Nước theo khe nứt'), (8.16, 'karst5', 'Đá vôi tan dần')]

def khung3(img, add, u, D):
    return play(img, u, D, 9, 3, SHOTS)
