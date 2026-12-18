from .common import play, BG

SHOTS = [(0, 'gauge2', 'Áp suất dư'), (8.57, 'abs', 'Áp suất tuyệt đối'), (13.89, 'back2', 'Màn hình hiện 2,3')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 8)
