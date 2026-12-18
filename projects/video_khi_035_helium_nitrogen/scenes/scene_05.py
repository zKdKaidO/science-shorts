from .common import play, BG

SHOTS = [(0, 'ke_mv', 'Nhẹ thì phải nhanh'), (9.97, 'quarter', 'Một phần tư khối lượng')]

def khung5(img, add, u, D):
    return play(img, u, D, BG, 5, SHOTS, 8)
