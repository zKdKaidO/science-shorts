from .common import play

SHOTS = [(0, 'roadice', 'Vì sao rắc muối lên đường?'), (9.973, 'icecream', 'Cùng một nguyên lí')]

def khung9(img, add, u, D):
    return play(img, u, D, 10, 9, SHOTS)
