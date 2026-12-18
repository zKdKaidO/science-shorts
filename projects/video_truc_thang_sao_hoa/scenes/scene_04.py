from .common import play

SHOTS = [(0, 'mars6', 'Lực nâng đến từ đâu?'), (12.48, 'mars7', 'Quét qua nhiều khí hơn')]

def khung4(img, add, u, D):
    return play(img, u, D, 5, 4, SHOTS)
