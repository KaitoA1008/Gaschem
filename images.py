"""Ảnh cho web: cắt, thu nhỏ, đổi sang WebP từ img-original/ (tải từ web cũ của Gaschem). Chạy: python -I images.py"""
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
SRC, OUT = ROOT / "img-original", ROOT / "img"
OUT.mkdir(exist_ok=True)

def load(n):
    return Image.open(next(SRC.glob(f"{n:02d}.*"))).convert("RGBA")

def save(im, name, width=900):
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(OUT / f"{name}.webp", "WEBP", quality=82, method=6)

def trim(im):
    """Cắt viền trong suốt hoặc trắng quanh ảnh sản phẩm."""
    box = im.getchannel("A").point(lambda a: 255 if a > 10 else 0).getbbox()
    im = im.crop(box)
    flat = Image.new("RGB", im.size, "white"); flat.paste(im, mask=im.getchannel("A"))
    box = ImageChops.difference(flat, Image.new("RGB", im.size, "white")).point(lambda v: 255 if v > 12 else 0).getbbox()
    return im.crop(box)

save(trim(load(1)), "logo", 420)
for n, name in [(19, "fixed"), (20, "dial"), (21, "demand"), (22, "vari"), (23, "c10"), (24, "adapters"), (25, "trigger")]:
    save(trim(load(n)), "p-" + name, 700)
save(load(18), "hero", 1920)
save(load(26), "pipes", 1600)
# Ảnh ứng dụng có chữ in sẵn ở đáy: cắt bỏ, chữ viết bằng HTML
for n, name, cut in [(10, "systems", .22), (11, "o2h2", .18), (12, "oilgas", .18), (13, "marine", .18), (14, "compliance", .18), (15, "lab", .18), (16, "environment", .18), (17, "detection", .18)]:
    im = load(n); save(im.crop((0, 0, im.width, round(im.height * (1 - cut)))), "a-" + name, 768)
for n, name in [(44, "g-labroom"), (30, "g-labbench"), (36, "g-manifold1"), (42, "g-manifold2"), (38, "g-manifold3"), (31, "g-oven"), (32, "g-pump"),
                (33, "g-filling"), (29, "g-connectors"), (37, "g-panel1"), (27, "g-panel2"), (9, "g-panel3"), (45, "d-drawings"), (48, "d-cad"),
                (8, "e-roller"), (34, "e-clamp"), (35, "e-scales")]:
    save(load(n), name, 900)
print(len(list(OUT.glob("*.webp"))), "images", sum(p.stat().st_size for p in OUT.glob("*.webp")) // 1024, "KB")

# Ảnh công trình Jun gửi qua WhatsApp ngày 26/12 (thay bản cũ cùng cảnh). Tên = giờ gửi.
JUN = {"56": "c-unit", "57 (1)": "c-tank", "57 (2)": "g-labbench", "57 (3)": "g-manifold2", "58": "g-manifold1", "58 (1)": "g-panel3", "58 (2)": "j-hall",
       "58 (3)": "j-station", "59": "g-labroom", "59 (1)": "j-cabinets", "59 (2)": "j-machine"}
for t, name in JUN.items():
    n, _, k = t.partition(" ")
    im = Image.open(ROOT / "jun-photos" / f"WhatsApp Image 2026-12-26 at 15.07.{n}{' ' + k if k else ''}.jpeg").convert("RGB")
    if name == "j-machine":  # ảnh gốc bị nằm ngang
        im = im.transpose(Image.Transpose.ROTATE_270)
    save(im, name, 900)

# Ảnh sản phẩm tách nền (loang từ viền để kim loại sáng ở giữa không bị thủng)
from PIL import ImageDraw, ImageFilter
for n in ["fixed", "dial", "demand", "vari", "trigger", "c10", "adapters"]:
    src = Image.open(OUT / f"p-{n}.webp").convert("RGBA")
    flat = Image.new("RGB", (src.width + 4, src.height + 4), "white"); flat.paste(src, (2, 2), src.getchannel("A"))
    work = flat.copy()
    for xy in [(0, 0), (flat.width - 1, 0), (0, flat.height - 1), (flat.width - 1, flat.height - 1)]:
        ImageDraw.floodfill(work, xy, (255, 0, 255), thresh=22)
    alpha = Image.new("L", flat.size, 255)
    alpha.putdata([0 if p == (255, 0, 255) else 255 for p in work.getdata()])
    cut = flat.convert("RGBA"); cut.putalpha(alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.6)))
    cut.crop(cut.getchannel("A").point(lambda a: 255 if a > 10 else 0).getbbox()).save(OUT / f"cut-{n}.webp", "WEBP", quality=90, method=6)

# Logo trắng cho thanh đầu màu xanh
a = load(1)
a = a.crop(a.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox())
white = Image.new("RGBA", a.size, (255, 255, 255, 0)); white.putalpha(a.getchannel("A"))
save(white, "logo-white", 420)
