"""Query tabel customers."""
from database.connection import get_cursor


def search(keyword: str = "") -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT id, name, phone, registered_at FROM customers "
            "WHERE name LIKE %s OR phone LIKE %s ORDER BY id",
            (f"%{keyword}%", f"%{keyword}%"),
        )
        return cursor.fetchall()


def create(data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute("INSERT INTO customers (name, phone) VALUES (%s, %s)",
                       (data["name"], data["phone"]))


def update(item_id: int, data: dict) -> None:
    with get_cursor() as cursor:
        cursor.execute("UPDATE customers SET name = %s, phone = %s WHERE id = %s",
                       (data["name"], data["phone"], item_id))


def delete(item_id: int) -> None:
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM customers WHERE id = %s", (item_id,))


def history(customer_id: int) -> list[dict]:
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT s.session_date, p.name AS package_name, s.status "
            "FROM sessions s JOIN packages p ON p.id = s.package_id "
            "WHERE s.customer_id = %s ORDER BY s.session_date DESC",
            (customer_id,),
        )
        return cursor.fetchall()

    #asdasoidhjasdhasdoi
