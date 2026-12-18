from .common import play

SHOTS = [(0, 'room', 'Nhiệt truyền theo chiều nào?'), (8.273, 'reverse', 'Cùng vật liệu, hai vai trò')]

def khung7(img, add, u, D):
    return play(img, u, D, 1, 7, SHOTS)
