from .common import play

SHOTS = [(0, 'onion0', 'Dao ở thớt, mắt lại cay'), (8.18, 'onion1', 'Điều gì vừa thay đổi?')]

def khung1(img, add, u, D):
    return play(img, u, D, 6, 1, SHOTS)
