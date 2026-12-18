# Rancangan: Photo Booth Studio Management System

## 1. Analisis kebutuhan
Pengguna: admin studio. Pelanggan hanya berpose di depan webcam.

| Prioritas | Modul |
|---|---|
| 1 (wajib untuk nilai) | Database, CRUD pelanggan dan paket, laporan, menu + keluar |
| 2 (inti aplikasi) | Login, sesi foto, webcam, photo strip, transaksi |
| 3 (jika sempat) | Dashboard statistik, CRUD template, galeri, edit foto, pengaturan |

Nonfungsional: parameterized query, password di-hash (PBKDF2), validasi input, penanganan webcam/database gagal.

## 2. Arsitektur
```mermaid
flowchart TD
  UI[screens: Textual] --> M[models: query SQL]
  UI --> S[services: kamera, edit, strip]
  M --> DB[(MySQL)]
  S --> F[storage: file foto]
```
- Preview webcam memakai jendela OpenCV terpisah, bukan di dalam terminal.
- Pengaturan disimpan di file lokal, bukan tabel.

## 3. ERD
```mermaid
erDiagram
  users ||--o{ sessions : menangani
  customers ||--o{ sessions : memesan
  packages ||--o{ sessions : dipakai
  templates ||--o{ sessions : dipakai
  sessions ||--o{ photos : menghasilkan
  sessions ||--o| transactions : dibayar
```
Kolom lengkap ada di `database/schema.sql`.

Aturan hapus: data yang sudah dipakai sesi tidak bisa dihapus (menjaga riwayat). Foto ikut terhapus bersama sesinya (file fisik dihapus oleh aplikasi).

## 4. Usulan pembagian tugas
| Anggota | Bagian |
|---|---|
| 1 | Database, koneksi, login |
| 2 | Pelanggan, paket, template |
| 3 | Webcam, edit foto, photo strip, galeri |
| 4 | Sesi, transaksi, laporan, dashboard |
