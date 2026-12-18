from .common import play

SHOTS = [(0, 'leaf4', 'Phóng lớn mặt lá'), (14.44, 'leaf5', 'Khí khổng mở ra')]

def khung3(img, add, u, D):
    return play(img, u, D, 4, 3, SHOTS)
