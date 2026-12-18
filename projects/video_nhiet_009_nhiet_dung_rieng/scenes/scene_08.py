from .common import play

SHOTS = [(0, 'diffc', 'Thêm 84 giây'), (6.893, 'resc', 'Kết quả minh họa')]

def khung8(img, add, u, D):
    return play(img, u, D, 2, 8, SHOTS)
