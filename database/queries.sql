USE photobooth_db;

-- 1. Detail sesi (JOIN)
SELECT s.id, c.name AS pelanggan, p.name AS paket, t.name AS template, s.status, s.session_date
FROM sessions s
JOIN customers c ON c.id = s.customer_id
JOIN packages p ON p.id = s.package_id
JOIN templates t ON t.id = s.template_id
ORDER BY s.session_date DESC;

-- 2. Paket paling populer (LEFT JOIN + COUNT + GROUP BY)
SELECT p.name, COUNT(s.id) AS jumlah_sesi
FROM packages p
LEFT JOIN sessions s ON s.package_id = p.id AND s.status <> 'batal'
GROUP BY p.id, p.name
ORDER BY jumlah_sesi DESC;

-- 3. Pendapatan bulanan (SUM + GROUP BY)
SELECT DATE_FORMAT(created_at, '%Y-%m') AS bulan, COUNT(*) AS jumlah_transaksi, SUM(amount) AS pendapatan
FROM transactions
WHERE status = 'lunas'
GROUP BY bulan
ORDER BY bulan;
