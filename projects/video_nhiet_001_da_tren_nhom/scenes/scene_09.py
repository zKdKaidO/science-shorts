from .common import play

SHOTS = [(0, 'race', 'Cùng kích thước, cùng lúc'), (8.053, 'melt', 'Hãy so lượng nước tan')]

def khung9(img, add, u, D):
    return play(img, u, D, 1, 9, SHOTS)
