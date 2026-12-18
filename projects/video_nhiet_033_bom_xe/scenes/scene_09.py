from .common import play

SHOTS = [(0, 'pump', 'Trở lại chiếc bơm'), (10.253, 'firstlaw', 'Hai cách đổi nội năng')]

def khung9(img, add, u, D):
    return play(img, u, D, 5, 9, SHOTS)
