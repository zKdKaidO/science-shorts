from .common import play

SHOTS = [(0, 'karst2', 'Nước mưa thấm qua đất'), (13.54, 'karst3', 'Một dung dịch acid yếu')]

def khung2(img, add, u, D):
    return play(img, u, D, 9, 2, SHOTS)
