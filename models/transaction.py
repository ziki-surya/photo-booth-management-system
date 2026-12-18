"""Query tabel transactions."""
from database.connection import get_cursor


def _fetch(sql: str, params: tuple = ()) -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute(sql, params)
        return cursor.fetchall()


def search(keyword: str = "") -> list[dict]:
    return _fetch(
        "SELECT tr.id, tr.session_id, tr.amount, tr.method, tr.status, "
        "tr.created_at, c.name AS customer_name, p.name AS package_name "
        "FROM transactions tr "
        "JOIN sessions s ON s.id = tr.session_id "
        "JOIN customers c ON c.id = s.customer_id "
        "JOIN packages p ON p.id = s.package_id "
        "WHERE c.name LIKE %s ORDER BY tr.id DESC", (f"%{keyword}%",))


def session_options() -> list[dict]:
    return _fetch(
        "SELECT s.id, c.name AS customer_name, p.name AS package_name, p.price "
        "FROM sessions s JOIN customers c ON c.id = s.customer_id "
        "JOIN packages p ON p.id = s.package_id "
        "WHERE s.status <> 'batal' ORDER BY s.id DESC")


def create(data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO transactions (session_id, amount, method, status) "
            "VALUES (%s, %s, %s, %s)",
            (data["session_id"], data["amount"], data["method"], data["status"]))


def update(item_id: int, data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute(
            "UPDATE transactions SET session_id = %s, amount = %s, "
            "method = %s, status = %s WHERE id = %s",
            (data["session_id"], data["amount"], data["method"],
             data["status"], item_id))


def delete(item_id: int) -> None:
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM transactions WHERE id = %s", (item_id,))
