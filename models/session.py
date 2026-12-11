"""Query tabel sessions."""
from database.connection import get_cursor


def search(keyword: str = "") -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT s.id, s.customer_id, s.package_id, s.template_id, "
            "s.photo_count, s.status, s.session_date, c.name AS customer_name, "
            "p.name AS package_name, t.name AS template_name "
            "FROM sessions s "
            "JOIN customers c ON c.id = s.customer_id "
            "JOIN packages p ON p.id = s.package_id "
            "JOIN templates t ON t.id = s.template_id "
            "WHERE c.name LIKE %s ORDER BY s.id DESC",
            (f"%{keyword}%",))
        return cursor.fetchall()


def options() -> dict[str, list[dict]]:
    """Data untuk pilihan dropdown."""
    queries = {
        "customer_id": "SELECT id, name FROM customers ORDER BY name",
        "package_id": "SELECT id, name, max_photos FROM packages "
                      "WHERE is_active = TRUE ORDER BY id",
        "template_id": "SELECT id, name, frame_count FROM templates ORDER BY id",
    }
    result = {}
    with get_cursor() as cursor:
        for key, sql in queries.items():
            cursor.execute(sql)
            result[key] = cursor.fetchall()
    return result


def create(data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO sessions (customer_id, package_id, template_id, "
            "user_id, photo_count, status) VALUES (%s, %s, %s, %s, %s, %s)",
            (data["customer_id"], data["package_id"], data["template_id"],
             data["user_id"], data["photo_count"], data["status"]))


def update(item_id: int, data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "UPDATE sessions SET customer_id = %s, package_id = %s, "
            "template_id = %s, photo_count = %s, status = %s WHERE id = %s",
            (data["customer_id"], data["package_id"], data["template_id"],
             data["photo_count"], data["status"], item_id))


def cancel(item_id: int) -> None:
    with get_cursor() as cursor:
        cursor.execute("UPDATE sessions SET status = 'batal' WHERE id = %s",
                       (item_id,))
