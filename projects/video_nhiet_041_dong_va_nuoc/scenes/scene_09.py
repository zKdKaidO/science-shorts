from .common import play

SHOTS = [(0, 'sea', 'Biển điều hòa nhiệt'), (9.213, 'middleok', 'Kiểm tra trước khi tính')]

def khung9(img, add, u, D):
    return play(img, u, D, 6, 9, SHOTS)
