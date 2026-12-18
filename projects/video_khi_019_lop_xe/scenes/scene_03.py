from .common import play, BG

SHOTS = [(0, 'onehit', 'Một phân tử va thành'), (7.27, 'hothits', 'Nhanh hơn, va mạnh hơn')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 8)
