from .common import play

SHOTS = [(0, 'latent', 'Nhiệt hóa hơi riêng'), (8.133, 'kiloheat', 'Tính cho khối lượng m')]

def khung3(img, add, u, D):
    return play(img, u, D, 4, 3, SHOTS)
