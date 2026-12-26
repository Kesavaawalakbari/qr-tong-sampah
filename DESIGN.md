# Design System: PILAH SAMPAH, Desa Bolon

Arah: **layanan lingkungan modern** (foto besar, blok warna tegas, kartu berfoto), mengikuti referensi yang dipilih.

## Warna
| Token | Nilai | Pemakaian |
|---|---|---|
| `--green` | #1F6B39 | warna utama, tombol |
| `--deep` | #14291D | topbar, footer, section gelap |
| `--orange` | #F29A1F | tombol utama, band langkah |
| `--cream` | #F4F3EE | latar section |
| `--ink` | #1D261F | teks |

Aksen kategori: Residu #C0503D, Anorganik #E0A21B, Organik #4C8A3F.

## Tipografi
- Heading: **Manrope** 600–700, letter-spacing -0.02em.
- Body: **DM Sans** 400–500, 17px, line-height 1.65.
- Skala: H1 `clamp(2.1rem, 6vw, 3.5rem)`, H2 `clamp(1.6rem, 4vw, 2.25rem)`, H3 1.2rem.
- Font disimpan di `site/assets/fonts/` (tanpa permintaan ke server luar).

## Layout dan komponen
- Mobile-first, lebar maksimum 1120px, radius 6px (tombol) dan 10px (kartu).
- Beranda: topbar, nav, hero foto dengan overlay, dua kartu promo, kartu kategori berfoto, band cara memilah, foto + angka, pesan lingkungan, footer.
- Kategori: hero foto ringkas, ubin ikon, daftar hindari (gelap), tips, tong lain.
- Angka di beranda dihitung dari `site/data/*.js`; jangan isi angka yang tidak nyata.
- Foto dari Wikimedia Commons; kredit di footer wajib dipertahankan.
- Ikon: Lucide (ISC). Tanpa emoji. Transisi mati bila `prefers-reduced-motion`.

URL `/residu/`, `/anorganik/`, `/organik/` tidak berubah, sehingga QR yang ada tetap berlaku.
