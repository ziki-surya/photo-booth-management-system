"""Satu-satunya tempat aplikasi membuka koneksi MySQL."""
from contextlib import contextmanager

import mysql.connector

from config import DB_CONFIG


@contextmanager
def get_cursor():
    """Buka koneksi, commit jika berhasil, rollback jika gagal, lalu tutup."""
    conn = mysql.connector.connect(**DB_CONFIG, connection_timeout=5)
    try:
        cursor = conn.cursor(dictionary=True)  # hasil berupa dictionary
        yield cursor
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
