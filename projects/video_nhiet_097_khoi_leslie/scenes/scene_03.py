from .common import play

SHOTS = [(0, 'radiate', 'Bức xạ nhiệt'), (9.813, 'sensor', 'Tín hiệu hồng ngoại')]

def khung3(img, add, u, D):
    return play(img, u, D, 13, 3, SHOTS)
