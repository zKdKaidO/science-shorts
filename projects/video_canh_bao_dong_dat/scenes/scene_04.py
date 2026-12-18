from .common import play

SHOTS = [(0, 'quake6', 'Từ trạm đo đến điện thoại'), (8.2, 'quake7', 'Tin đến trước rung mạnh')]

def khung4(img, add, u, D):
    return play(img, u, D, 3, 4, SHOTS)
