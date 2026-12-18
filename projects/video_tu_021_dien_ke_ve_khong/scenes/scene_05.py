from .common import play, BG, TAG_TU

SHOTS = [(0, 'door', 'Khung cửa đón nắng'), (8.05, 'rotcoil', 'Xoay cuộn dây')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 7, TAG_TU)
