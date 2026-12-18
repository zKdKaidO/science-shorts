from .common import play

SHOTS = [(0, 'tide4', 'Cùng hướng về Mặt Trăng'), (5.94, 'tide5', 'Xa hơn, hút yếu hơn')]

def khung3(img, add, u, D):
    return play(img, u, D, 7, 3, SHOTS)
