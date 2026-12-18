from .common import play

SHOTS = [(0, 'capacitysmall', 'Điều kiện thứ nhất'), (7.933, 'probes', 'Nhiệt dung nhỏ')]

def khung7(img, add, u, D):
    return play(img, u, D, 12, 7, SHOTS)
