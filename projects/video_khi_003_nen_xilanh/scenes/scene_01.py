from .common import play, BG

SHOTS = [(0, 'syr40', '40 mL không khí'), (2.71, 'push', 'Đẩy vào nửa quãng')]

def khung1(img, add, u, D):
    return play(img, u, D, BG, 1, SHOTS, 8)
