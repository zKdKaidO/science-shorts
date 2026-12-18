from .common import play

SHOTS = [(0, 'steamval', 'Đổi sang một kilôgam'), (5.973, 'threebars', 'Cùng 1 kg nước')]

def khung8(img, add, u, D):
    return play(img, u, D, 4, 8, SHOTS)
