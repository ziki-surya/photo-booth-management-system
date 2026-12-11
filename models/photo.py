"""Query tabel photos."""
from database.connection import get_cursor


def save_session_photos(session_id: int, paths: list[str]) -> None:
    """Simpan path foto dan selesaikan sesi dalam satu transaksi."""
    with get_cursor() as cursor:
        cursor.executemany(
            "INSERT INTO photos (session_id, file_path) VALUES (%s, %s)",
            [(session_id, path) for path in paths])
        cursor.execute("UPDATE sessions SET status = 'selesai' WHERE id = %s",
                       (session_id,))


def strip_data(session_id: int) -> tuple[dict, list[str]]:
    """Template sesi dan foto terbaru sebanyak jumlah frame."""
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT t.frame_count, t.background_color, t.decoration, "
            "t.border_width, t.spacing FROM sessions s "
            "JOIN templates t ON t.id = s.template_id WHERE s.id = %s",
            (session_id,))
        template = cursor.fetchone()
        cursor.execute(
            "SELECT file_path FROM photos WHERE session_id = %s "
            "AND photo_type = 'asli' ORDER BY id DESC LIMIT %s",
            (session_id, template["frame_count"]))
        paths = [row["file_path"] for row in cursor.fetchall()]
    return template, paths[::-1]  # urutkan sesuai waktu pengambilan


def save_strip(session_id: int, path: str) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO photos (session_id, file_path, photo_type) "
            "VALUES (%s, %s, 'strip')", (session_id, path))
