from .common import play

SHOTS = [(0, 'bat', 'Cú đánh của mặt vợt'), (10.013, 'hit', 'Phân tử gặp piston')]

def khung5(img, add, u, D):
    return play(img, u, D, 5, 5, SHOTS)
