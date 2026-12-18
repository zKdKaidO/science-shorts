from .common import play

SHOTS = [(0, 'leaf2', 'Thử thêm túi rỗng'), (10.22, 'leaf3', 'Chỉ một túi có lá')]

def khung2(img, add, u, D):
    return play(img, u, D, 4, 2, SHOTS)
