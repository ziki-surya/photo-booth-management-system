# Photo Booth Studio Management System

Aplikasi TUI (Python + MySQL) untuk operasional studio photo booth.

## a. Deskripsi dan studi kasus
Studio photo booth perlu mencatat pelanggan, paket, sesi foto, dan pembayaran,
sekaligus mengambil foto dan menyusunnya menjadi photo strip. Dengan aplikasi ini
admin mengerjakan semuanya dari satu terminal, dan pendapatan dapat direkap otomatis.

Alur: login → data pelanggan → buat sesi (paket + template) → ambil foto →
photo strip → transaksi → laporan.

## b. Struktur basis data (`photobooth_db`)
| Tabel | Isi | Relasi (foreign key) |
|-------|-----|----------------------|
| users | akun admin | ------------- |
| customers | pelanggan | ---------- |
| packages | harga dan batas foto | - |
| templates | desain photo strip | - |
| sessions | sesi foto | customers, packages, templates, users |
| photos | lokasi file foto | sessions (ON DELETE CASCADE) |
| transactions | pembayaran | sessions (satu sesi satu transaksi) |

```mermaid
erDiagram
  users ||--o{ sessions : menangani
  customers ||--o{ sessions : memesan
  packages ||--o{ sessions : dipakai
  templates ||--o{ sessions : dipakai
  sessions ||--o{ photos : menghasilkan
  sessions ||--o| transactions : dibayar
```

Script: `database/schema.sql` (DDL), `database/seed.sql` (DML),
`database/queries.sql` (JOIN dan agregasi).

## c. Fitur
| Fitur | Tangkapan layar |
|-------|-----------------|
| Login dengan password ter-hash (PBKDF2) | ![Login](docs/screenshots/login.png) |
| Menu utama | ![Menu](docs/screenshots/menu.png) |
| CRUD pelanggan, pencarian, riwayat sesi | ![Pelanggan](docs/screenshots/pelanggan.png) |
| CRUD paket | ![Paket](docs/screenshots/paket.png) |
| CRUD template | ![Template](docs/screenshots/template.png) |
| Sesi foto: buat, ubah, batalkan | ![Sesi](docs/screenshots/sesi.png) |
| Webcam: countdown, ulang, simpan | ![Kamera](docs/screenshots/kamera.png) |
| Photo strip | ![Strip](docs/screenshots/strip.png) |
| Galeri: cari, filter tanggal, buka, hapus foto | ![Galeri](docs/screenshots/galeri.png) |
| CRUD transaksi dan struk | ![Transaksi](docs/screenshots/transaksi.png) |
| Laporan ringkasan, harian, bulanan, paket populer | ![Laporan](docs/screenshots/laporan.png) |

## d. Pembagian tugas
| Nama (NIM) | Branch | Bagian |
|------------|--------|--------|
| widiaadnyani | fitur-database-login | database, koneksi, login, README |
| ziki-surya | fitur-master-data | pelanggan, paket, template, kerangka CRUD |
| marlitaaacantik | fitur-foto | webcam, photo strip, galeri |
| intan0828 | fitur-transaksi | sesi, transaksi, laporan |

## e. Instalasi dan menjalankan
Kebutuhan: Windows 10/11, Python 3.10+, XAMPP, webcam.

1. Clone repository, lalu buka foldernya di terminal.
2. Nyalakan MySQL di XAMPP. Di phpMyAdmin import `database/schema.sql`,
   lalu `database/seed.sql` (sekali saja).
3. Jalankan:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python main.py
   ```
4. Login contoh: `admin` / `admin123`.

Jika user MySQL berbeda, buat `db_config.json`:
```json
{"user": "root", "password": "isi_password"}
```

Pengaturan kamera, countdown, dan format strip ada di `config.py`.

### Struktur folder
- `screens/` tampilan, `models/` query SQL, `services/` login, kamera, strip
- `database/` koneksi dan script SQL, `storage/` hasil foto (tidak di-commit)
