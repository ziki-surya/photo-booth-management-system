"""Query tabel users."""
from database.connection import get_cursor


def find_active_user(username: str) -> dict | None:
    with get_cursor() as cursor:
        cursor.execute(
            "SELECT id, username, password_hash, full_name FROM users "
            "WHERE username = %s AND is_active = TRUE",
            (username,),
        )
        return cursor.fetchone()
