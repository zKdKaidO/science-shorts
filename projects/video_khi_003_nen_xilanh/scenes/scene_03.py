from .common import play, BG

SHOTS = [(0, 'spike', 'Xem quay chậm'), (9.71, 'leak', 'Ống bị hở?'), (14.63, 'thermo3', 'Còn nhiệt độ')]

def khung3(img, add, u, D):
    return play(img, u, D, BG, 3, SHOTS, 8)
