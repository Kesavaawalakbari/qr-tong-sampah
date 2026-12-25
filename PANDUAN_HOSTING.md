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
Mengubah isi: edit `site/data/<kategori>.js` (daftar contoh, tips, catatan; kata pertama tiap contoh adalah nama ikon di `site/assets/icons.svg`). Mengubah warna: `site/assets/style.css` (blok `:root` dan `.residu`, `.anorganik`, `.organik`). Aturan desain: `DESIGN.md`.

## Hosting (Vercel)
Situs aktif di https://informasi-tong-sampah.vercel.app (project `informasi-tong-sampah`).
Setelah mengubah isi `site/`, unggah ulang:
```
vercel deploy --prod --cwd site
```

## Alamat QR Code
QR menunjuk ke `https://informasi-tong-sampah.vercel.app/…`. Jika alamat berubah, buat ulang:
```
pip install qrcode pillow
python tools/generate_qr.py https://alamat-anda.example
```
File baru otomatis menimpa isi `qr/` dan `label/`. Skrip menolak URL localhost.

## Sebelum mencetak
- Buka tiga alamat QR di HP (data seluler, bukan Wi-Fi rumah) dan pastikan halamannya benar.
- Scan ketiga label yang sudah dicetak. Cetak minimal 8x8 cm untuk bagian QR; laminasi atau pakai stiker tahan air.
- Jangan ubah alamat setelah label ditempel; jika domain harus pindah, buat pengalihan dari alamat lama.
