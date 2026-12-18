from .common import play, BG

SHOTS = [(0, 'rms', 'Tốc độ căn quân phương'), (5.29, 'ratio7', 'Căn bậc hai của 7'), (16.61, 'hist_rms', 'Helium vươn xa')]

def khung6(img, add, u, D):
    return play(img, u, D, BG, 6, SHOTS, 8)
