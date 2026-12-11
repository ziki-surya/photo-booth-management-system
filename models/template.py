"""Query tabel templates."""
from database.connection import get_cursor


def _values(data: dict) -> tuple:
    return (data["name"], data["frame_count"], data["background_color"],
            data["decoration"] or None, data["border_width"], data["spacing"])


def search(keyword: str = "") -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT id, name, frame_count, background_color, "
            "COALESCE(decoration, '') AS decoration, border_width, spacing "
            "FROM templates WHERE name LIKE %s ORDER BY id",
            (f"%{keyword}%",))
        return cursor.fetchall()


def create(data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO templates (name, frame_count, background_color, "
            "decoration, border_width, spacing) VALUES (%s, %s, %s, %s, %s, %s)",
            _values(data))


def update(item_id: int, data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "UPDATE templates SET name = %s, frame_count = %s, background_color = %s, "
            "decoration = %s, border_width = %s, spacing = %s WHERE id = %s",
            (*_values(data), item_id))


def delete(item_id: int) -> None:
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM templates WHERE id = %s", (item_id,))
