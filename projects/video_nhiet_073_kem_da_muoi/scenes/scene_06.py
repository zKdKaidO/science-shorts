from .common import play

SHOTS = [(0, 'meltenergy', 'Băng tan cần năng lượng'), (8.213, 'creamcold', 'Nhiệt đi từ túi kem ra ngoài')]

def khung6(img, add, u, D):
    return play(img, u, D, 10, 6, SHOTS)
