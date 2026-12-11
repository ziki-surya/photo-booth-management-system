"""Query galeri foto."""
from database.connection import get_cursor


def search(keyword: str = "", date: str = "") -> list[dict]:
    sql = (
        "SELECT ph.id, ph.session_id, c.name AS customer_name, "
        "p.name AS package_name, s.status, ph.photo_type, ph.taken_at, "
        "ph.file_path FROM photos ph "
        "JOIN sessions s ON s.id = ph.session_id "
        "JOIN customers c ON c.id = s.customer_id "
        "JOIN packages p ON p.id = s.package_id "
        "WHERE c.name LIKE %s")
    params = [f"%{keyword}%"]
    if date:
        sql += " AND DATE(ph.taken_at) = %s"
        params.append(date)
    with get_cursor() as cursor:
        cursor.execute(sql + " ORDER BY ph.id DESC", params)
        return cursor.fetchall()


def delete(photo_id: int) -> None:
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM photos WHERE id = %s", (photo_id,))
