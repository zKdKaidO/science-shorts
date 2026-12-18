from .common import play

SHOTS = [(0, 'alflow', 'Nhôm bù nhiệt nhanh'), (8.813, 'wdflow', 'Gỗ lạnh đi ngay dưới đá')]

def khung6(img, add, u, D):
    return play(img, u, D, 1, 6, SHOTS)
