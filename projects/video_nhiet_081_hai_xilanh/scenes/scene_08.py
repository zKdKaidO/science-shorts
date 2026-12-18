from .common import play

SHOTS = [(0, 'budget70', 'Bình B còn 70 J'), (8.853, 'compare', 'So nhiệt độ')]

def khung8(img, add, u, D):
    return play(img, u, D, 11, 8, SHOTS)
