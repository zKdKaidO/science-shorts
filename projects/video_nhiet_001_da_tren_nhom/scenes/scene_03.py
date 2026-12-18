from .common import play

SHOTS = [(0, 'road', 'Hai con đường truyền nhiệt'), (9.613, 'hand', 'Từ tay sang nhôm')]

def khung3(img, add, u, D):
    return play(img, u, D, 1, 3, SHOTS)
