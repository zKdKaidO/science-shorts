from .common import play

SHOTS = [(0, 'leaf10', 'Chiếc túi thay đổi điều gì?'), (11.18, 'leaf11', 'Từ đất lên không khí')]

def khung6(img, add, u, D):
    return play(img, u, D, 4, 6, SHOTS)
