from .common import play

SHOTS = [(0, 'skin', 'Đầu ngón tay nguội đi'), (6.853, 'wood', 'Gỗ dẫn nhiệt chậm')]

def khung4(img, add, u, D):
    return play(img, u, D, 1, 4, SHOTS)
