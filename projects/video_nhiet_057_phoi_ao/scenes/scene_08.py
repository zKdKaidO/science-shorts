from .common import play

SHOTS = [(0, 'closet', 'Phơi trong hộp kín'), (8.393, 'wind', 'Thoáng khí có ích gì?')]

def khung8(img, add, u, D):
    return play(img, u, D, 8, 8, SHOTS)
