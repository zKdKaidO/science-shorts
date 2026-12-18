from .common import play

SHOTS = [(0, 'ledger30', 'Nhận 30 J công'), (5.993, 'coolwall', 'Truyền ra 10 J nhiệt')]

def khung7(img, add, u, D):
    return play(img, u, D, 5, 7, SHOTS)
