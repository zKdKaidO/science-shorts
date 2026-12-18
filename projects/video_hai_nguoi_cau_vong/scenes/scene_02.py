from .common import play

SHOTS = [(0, 'rain2', 'Theo một tia nắng'), (15.76, 'rain3', 'Một lần phản xạ')]

def khung2(img, add, u, D):
    return play(img, u, D, 10, 2, SHOTS)
