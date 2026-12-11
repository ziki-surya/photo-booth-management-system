"""Query tabel packages."""
from database.connection import get_cursor


def search(keyword: str = "") -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT id, name, price, max_photos FROM packages "
            "WHERE name LIKE %s ORDER BY id",
            (f"%{keyword}%",),
        )
        return cursor.fetchall()


def create(data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO packages (name, price, max_photos) VALUES (%s, %s, %s)",
            (data["name"], data["price"], data["max_photos"]))


def update(item_id: int, data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "UPDATE packages SET name = %s, price = %s, max_photos = %s WHERE id = %s",
            (data["name"], data["price"], data["max_photos"], item_id))


def delete(item_id: int) -> None:
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM packages WHERE id = %s", (item_id,))
