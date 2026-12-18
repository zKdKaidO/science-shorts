from .common import play

SHOTS = [(0, 'skinwet', 'Nước mang năng lượng đi'), (9.173, 'coolskin', 'Vì sao vừa tắm xong thấy lạnh?')]

def khung9(img, add, u, D):
    return play(img, u, D, 8, 9, SHOTS)
