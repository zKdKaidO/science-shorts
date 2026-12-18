from .common import play

SHOTS = [(0, 'expand', 'Đảo chiều quá trình'), (7.213, 'coldgas', 'Giãn nở có sinh công')]

def khung8(img, add, u, D):
    return play(img, u, D, 5, 8, SHOTS)
