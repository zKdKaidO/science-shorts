"""Ghép test_frame, các ảnh cắt và khung video thành tong_hop.png."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
F = ImageFont.truetype(str(H.parent / "fonts" / "BeVietnamPro-SemiBold.ttf"), 24) if (H.parent / "fonts" / "BeVietnamPro-SemiBold.ttf").exists() else ImageFont.truetype(str(next((H.parent / "fonts").glob("BeVietnam*"))), 24)
TEN = [("canh_cau_mesh", "Mesh3D: cạnh cầu"), ("canh_cau_scene3", "Scene3: cạnh cầu"), ("mui_ten_mesh", "Mesh3D: mũi tên"), ("day_7do", "Dây 2 px, 7°"),
       ("day_30do", "Dây 2 px, 30°"), ("day_45do", "Dây 2 px, 45°"), ("vong_tron_20", "Vòng tròn r = 20"), ("song_ngan", "Sóng bước 14 px"),
       ("chu_chip", "Chữ chip"), ("chu_ribbon", "Chữ ribbon"), ("phu_de", "Phụ đề"), ("vien_chu_cung_mau_nen_x4", "Rìa chữ cùng màu nền, tương phản x4")]
KH = [("song_dien_tu_02", "Sóng điện từ, khung 2"), ("luc_tu_lorentz_07", "Lực Lorentz, khung 7"), ("kinh_roman_04", "Kính Roman, khung 4")]
im = Image.new("RGB", (3060, 2700), (34, 36, 42)); d = ImageDraw.Draw(im)
def dan(p, x, y, w, h, t, loc=Image.LANCZOS):
    im.paste(Image.open(p).convert("RGB").resize((w, h), loc), (x, y + 34)); d.text((x, y), t, font=F, fill=(240, 240, 240))
dan(H / "test_frame.png", 20, 10, 1080, 1920, "test_frame.png (1:1)")
for i, (f, t) in enumerate(TEN):
    dan(H / ("crop_%s.png" % f), 1130 + i % 4 * 480, 10 + i // 4 * 440, 384, 384, t, Image.NEAREST)
for i, (f, t) in enumerate(KH):
    dan(H / ("khung_%s.png" % f), 1130 + i * 480, 1340, 450, 800, t)
dan(H / "nen_sau_nen_x12.png", 2570, 1340, 450, 800, "Nền mặc định sau nén, sáng x12")
dan(H / "gradient_x9.png", 1130, 2190, 900, 440, "Gradient #05070c đến #121826, sáng x9")
im.crop((0, 0, 3060, 2690)).save(H / "tong_hop.png")
