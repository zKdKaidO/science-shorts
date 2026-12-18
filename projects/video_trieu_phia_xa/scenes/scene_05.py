from .common import play

SHOTS = [(0, 'tide8', 'Lực tạo triều'), (8.22, 'tide9', 'Hai vùng nước dâng')]

def khung5(img, add, u, D):
    return play(img, u, D, 7, 5, SHOTS)
