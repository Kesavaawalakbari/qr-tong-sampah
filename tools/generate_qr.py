"""Membuat QR Code PNG dan label siap cetak.
Pakai:  python3 tools/generate_qr.py https://alamat-website-anda.id
Tanpa argumen, memakai BASE_URL bawaan di bawah."""
import sys, os
import qrcode
from qrcode.constants import ERROR_CORRECT_Q
from PIL import Image, ImageDraw, ImageFont

BASE_URL = "https://informasi-tong-sampah.vercel.app"
if len(sys.argv) > 1:
    BASE_URL = sys.argv[1]
BASE_URL = BASE_URL.rstrip("/")
assert BASE_URL.startswith("https://") and "localhost" not in BASE_URL and "127.0.0.1" not in BASE_URL, "URL harus https publik, bukan localhost"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = "/usr/share/fonts/truetype/liberation/LiberationSans-"
FB = LIB + "Bold.ttf" if os.path.exists(LIB + "Bold.ttf") else "arialbd.ttf"
FR = LIB + "Regular.ttf" if os.path.exists(LIB + "Regular.ttf") else "arial.ttf"
CATS = [
    ("residu", "MERAH", "SAMPAH RESIDU", (211, 47, 47), (255, 255, 255)),
    ("anorganik", "KUNING", "SAMPAH ANORGANIK", (249, 168, 37), (43, 29, 0)),
    ("organik", "HIJAU", "SAMPAH ORGANIK", (46, 125, 50), (255, 255, 255)),
]
f = lambda p, s: ImageFont.truetype(p, s)

def center(d, text, y, font, fill, W):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)

def qr_img(url, color, size):
    q = qrcode.QRCode(error_correction=ERROR_CORRECT_Q, box_size=20, border=4)
    q.add_data(url); q.make(fit=True)
    return q.make_image(fill_color="black", back_color="white").convert("RGB").resize((size, size), Image.NEAREST)

for key, warna, judul, col, txt in CATS:
    url = f"{BASE_URL}/{key}/"
    # QR polos 2000x2000 px
    qr_img(url, col, 2000).save(f"{ROOT}/qr/qr-{key}.png", dpi=(300, 300))
    # Label A6 (105x148 mm) 300 dpi
    W, H = 1240, 1748
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 430], fill=col)
    center(d, f"TONG {warna}", 70, f(FB, 150), txt, W)
    center(d, judul, 260, f(FB, 100), txt, W)
    center(d, "SCAN UNTUK MELIHAT", 480, f(FB, 80), (31, 41, 51), W)
    center(d, "SAMPAH APA YANG BOLEH DIBUANG", 575, f(FB, 60), (31, 41, 51), W)
    B = 840; x0 = (W - B) // 2; y0 = 680
    d.rounded_rectangle([x0, y0, x0 + B, y0 + B], radius=50, outline=col, width=24, fill="white")
    qs = B - 60
    im.paste(qr_img(url, col, qs), (x0 + 30, y0 + 30))
    center(d, "Arahkan kamera HP ke kode ini", 1535, f(FR, 46), (82, 96, 109), W)
    d.rectangle([0, H - 150, W, H], fill=col)
    center(d, "Program Edukasi Pemilahan Sampah – Desa Bolon", H - 105, f(FB, 46), txt, W)
    im.save(f"{ROOT}/label/label-{key}.png", dpi=(300, 300))
    print(key, "->", url)
