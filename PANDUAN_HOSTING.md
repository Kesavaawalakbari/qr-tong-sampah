# Panduan Singkat Hosting – QR Tong Sampah Desa Bolon

## Struktur proyek
```
site/            <- seluruh isi ini yang diunggah ke hosting
  index.html     (menu 3 kategori)
  residu/ anorganik/ organik/   (satu halaman per tong)
  data/*.js      (ISI KONTEN tiap kategori – ubah di sini)
  assets/        (style.css, app.js)
qr/              QR Code PNG 2000x2000 px
label/           Label siap cetak A6 (105x148 mm, 300 dpi)
tools/generate_qr.py   pembuat QR + label
```
Mengubah isi: edit `site/data/<kategori>.js` (daftar contoh, tips, catatan). Mengubah warna: `site/assets/style.css` (blok `.theme-...`).

## Hosting gratis dengan GitHub Pages (disarankan)
1. Buat repositori publik di GitHub bernama `qr-tong-sampah`.
2. Unggah isi folder `site/` (termasuk `.nojekyll`) ke cabang `main`, di bagian paling atas repositori.
3. Settings → Pages → Source: *Deploy from a branch*, branch `main`, folder `/ (root)` → Save.
4. Tunggu 1–2 menit. Buka `https://<username>.github.io/qr-tong-sampah/residu/` di HP untuk mengecek.

Alternatif: Netlify Drop (seret folder `site/` ke app.netlify.com/drop) atau Cloudflare Pages.

## Alamat QR Code
QR bawaan menunjuk ke `https://kesavaawalakbari.github.io/qr-tong-sampah/…`. Jika alamat hosting Anda berbeda, buat ulang:
```
pip install qrcode pillow
python3 tools/generate_qr.py https://alamat-anda.example
```
File baru otomatis menimpa isi `qr/` dan `label/`. Skrip menolak URL localhost.

## Sebelum mencetak
- Buka tiga alamat QR di HP (data seluler, bukan Wi-Fi rumah) dan pastikan halamannya benar.
- Scan ketiga label yang sudah dicetak. Cetak minimal 8x8 cm untuk bagian QR; laminasi atau pakai stiker tahan air.
- Jangan ubah alamat setelah label ditempel; jika domain harus pindah, buat pengalihan dari alamat lama.
