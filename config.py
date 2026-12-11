"""Konfigurasi database. Default sesuai XAMPP: user root tanpa password."""
import json
from pathlib import Path

DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "photobooth_db",
    "charset": "utf8mb4",
    "collation": "utf8mb4_general_ci",  # dikenali MariaDB (XAMPP)
}

# Jika setting laptop berbeda, buat db_config.json (tidak ikut di-commit).
_local = Path(__file__).with_name("db_config.json")
if _local.exists():
    DB_CONFIG.update(json.loads(_local.read_text(encoding="utf-8")))

# Webcam: ganti 0 menjadi 1 jika memakai webcam eksternal.
CAMERA_INDEX = 0
COUNTDOWN_SECONDS = 3

# Photo strip: ukuran tiap foto (lebar, tinggi) dan format "jpg" atau "png".
STRIP_PHOTO_SIZE = (480, 360)
STRIP_FORMAT = "jpg"
