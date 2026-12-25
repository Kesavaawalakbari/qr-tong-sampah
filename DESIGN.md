# Design System: PILAH SAMPAH, Desa Bolon

Arah: **Modern Eco-Friendly · Minimalist Nature · Warm & Clean**

## Warna
| Token | Nilai | Pemakaian |
|---|---|---|
| `--bg` | #F8F7F2 | latar utama |
| `--cream` | #F1EEE5 | latar section |
| `--forest` | #315C45 | warna utama, tombol, section pesan |
| `--sage` | #A8B89A | aksen natural |
| `--earth` | #8B7355 | aksen sekunder |
| `--ink` | #303630 | teks |
| `--white` | #FFFFFF | card |

Aksen kategori (hanya untuk ikon, garis, label, dan tombol kecil):

| Kategori | Aksen | Teks aksen | Latar lembut |
|---|---|---|---|
| Residu | #B5594A | #95453A | #F6E9E5 |
| Anorganik | #C99A2E | #7D5E14 | #F7EFD9 |
| Organik | #5F7F52 | #3F5E37 | #E9EFE3 |

"Teks aksen" lebih gelap supaya tetap terbaca di latar terang.

## Tipografi
- Heading: **Manrope** 600–700, letter-spacing -0.02em.
- Body: **DM Sans** 400–500, 17px, line-height 1.65.
- Skala: H1 `clamp(2.1rem, 6vw, 3.5rem)`, H2 `clamp(1.6rem, 4vw, 2.25rem)`, H3 1.2rem.
- Font disimpan di `site/assets/fonts/` (tanpa permintaan ke server luar).

## Layout
- Mobile-first, lebar maksimum 1080px, padding samping 20px.
- Spacing kelipatan 8px; jarak antar section 64px (HP) dan 96px (desktop).
- Radius 12px (kecil), 20px (card). Bayangan `0 1px 2px / 0 8px 24px` dengan opasitas 4–6%.
- Breakpoint: 640px dan 900px.

## Komponen
- **Nav**: logo daun, "PILAH SAMPAH / Desa Bolon", tautan Beranda, Jenis Sampah, Panduan.
- **Tombol**: primer (forest, pill, tinggi min. 48px) dan tautan berpanah.
- **Card kategori**: ikon, nama, warna tong, penjelasan, "Pelajari Selengkapnya"; hover naik 4px.
- **Langkah**: nomor 1–3 dengan garis pemisah tipis.
- **Grid contoh**: ubin ikon garis + nama, 2 kolom di HP, 3 di desktop.
- **Daftar hindari**: baris ikon + nama + tong tujuan.
- **Breadcrumb**, **blok tips bernomor**, **footer**.

## Gerak & aksesibilitas
- Transisi 180ms; dimatikan bila `prefers-reduced-motion`.
- Target sentuh minimal 44px, fokus keyboard terlihat.
- Ikon: Lucide (SVG inline, lisensi ISC). Tanpa emoji.

## Halaman
- Beranda: nav, hero (teks + foto), 3 kategori, cara memilah, pesan lingkungan, footer.
- Detail: nav, breadcrumb, hero, termasuk, hindari, tips, tong lain, tombol kembali, footer.

URL `/residu/`, `/anorganik/`, `/organik/` tidak berubah, sehingga QR yang ada tetap berlaku.
