from .common import play

SHOTS = [(0, 'readprobe', 'Điều kiện thứ hai'), (9.053, 'probeB', 'Đo ở vị trí thích hợp')]

def khung8(img, add, u, D):
    return play(img, u, D, 12, 8, SHOTS)
