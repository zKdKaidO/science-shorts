from .common import play, BG, TAG_TU

SHOTS = [(0, 'lenz', 'Định luật Lenz'), (3.17, 'energy', 'Năng lượng đi đâu'), (16.89, 'clocks', 'Đồng hồ nhận ra')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 7, TAG_TU)
