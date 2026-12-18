from .common import play

SHOTS = [(0, 'karst8', 'Mái vòm mỏng dần'), (14.7, 'karst9', 'Một hố sụt có thật')]

def khung5(img, add, u, D):
    return play(img, u, D, 9, 5, SHOTS)
