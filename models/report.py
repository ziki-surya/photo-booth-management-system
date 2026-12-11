"""Query laporan (agregasi, GROUP BY, JOIN)."""
from database.connection import get_cursor

REPORTS = {
    "Ringkasan": """
        SELECT (SELECT COUNT(*) FROM customers) AS pelanggan,
               (SELECT COUNT(*) FROM sessions) AS sesi,
               (SELECT COUNT(*) FROM sessions
                 WHERE DATE(session_date) = CURDATE()) AS sesi_hari_ini,
               (SELECT COUNT(*) FROM transactions) AS transaksi,
               (SELECT COALESCE(SUM(amount), 0) FROM transactions
                 WHERE status = 'lunas') AS pendapatan""",
    "Harian": """
        SELECT DATE(created_at) AS tanggal, COUNT(*) AS transaksi,
               SUM(amount) AS pendapatan
        FROM transactions WHERE status = 'lunas'
        GROUP BY DATE(created_at) ORDER BY tanggal DESC""",
    "Bulanan": """
        SELECT DATE_FORMAT(created_at, '%Y-%m') AS bulan, COUNT(*) AS transaksi,
               SUM(amount) AS pendapatan
        FROM transactions WHERE status = 'lunas'
        GROUP BY bulan ORDER BY bulan DESC""",
    "Paket populer": """
        SELECT p.name AS paket, COUNT(s.id) AS jumlah_sesi
        FROM packages p
        LEFT JOIN sessions s ON s.package_id = p.id AND s.status <> 'batal'
        GROUP BY p.id, p.name ORDER BY jumlah_sesi DESC""",
}


def run(title: str) -> tuple[list[str], list[dict]]:
    with get_cursor() as cursor:
        cursor.execute(REPORTS[title])
        rows = cursor.fetchall()
        return list(cursor.column_names), rows
