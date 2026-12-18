from .common import play, BG

SHOTS = [(0, 'dense', 'Cùng thể tích'), (6.41, 'eqn', 'Phương trình trạng thái')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 8)
