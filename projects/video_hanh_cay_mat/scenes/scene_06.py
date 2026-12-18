from .common import play

SHOTS = [(0, 'onion10', 'Hai hướng gió'), (10.76, 'onion11', 'Từ thớt tới mắt')]

def khung6(img, add, u, D):
    return play(img, u, D, 6, 6, SHOTS)
