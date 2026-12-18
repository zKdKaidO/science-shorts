from .common import play

SHOTS = [(0, 'wash4', 'Giữa những sợi vải'), (7.22, 'wash5', 'Chuỗi protein bám chặt')]

def khung3(img, add, u, D):
    return play(img, u, D, 2, 3, SHOTS)
