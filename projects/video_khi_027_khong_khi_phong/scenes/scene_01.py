from .common import play, BG

SHOTS = [(0, 'room', 'Căn phòng trống'), (12.71, 'guesses', 'Gam, kilôgam hay hơn?')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 8)
