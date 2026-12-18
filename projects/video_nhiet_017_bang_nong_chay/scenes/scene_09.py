from .common import play

SHOTS = [(0, 'plateau', 'Đoạn nằm ngang'), (9.693, 'drip', 'Đừng bỏ quên chiếc cân')]

def khung9(img, add, u, D):
    return play(img, u, D, 3, 9, SHOTS)
