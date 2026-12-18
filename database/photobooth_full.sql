-- Photo Booth Studio Management System (MySQL / MariaDB XAMPP)
CREATE DATABASE IF NOT EXISTS photobooth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE photobooth_db;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  full_name VARCHAR(100) NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE customers (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  phone VARCHAR(20) NOT NULL UNIQUE,
  registered_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE packages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL UNIQUE,
  price DECIMAL(10,2) NOT NULL CHECK (price >= 0),
  max_photos INT NOT NULL CHECK (max_photos > 0),
  is_active BOOLEAN NOT NULL DEFAULT TRUE
) ENGINE=InnoDB;

CREATE TABLE templates (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(80) NOT NULL UNIQUE,
  frame_count INT NOT NULL CHECK (frame_count BETWEEN 1 AND 4),
  background_color CHAR(7) NOT NULL DEFAULT '#FFFFFF',
  decoration VARCHAR(100),
  border_width INT NOT NULL DEFAULT 20,
  spacing INT NOT NULL DEFAULT 15
) ENGINE=InnoDB;

CREATE TABLE sessions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  customer_id INT NOT NULL,
  package_id INT NOT NULL,
  template_id INT NOT NULL,
  user_id INT NOT NULL,
  photo_count INT NOT NULL CHECK (photo_count > 0),
  status ENUM('pending','berlangsung','selesai','batal') NOT NULL DEFAULT 'pending',
  session_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (customer_id) REFERENCES customers(id),
  FOREIGN KEY (package_id) REFERENCES packages(id),
  FOREIGN KEY (template_id) REFERENCES templates(id),
  FOREIGN KEY (user_id) REFERENCES users(id)
) ENGINE=InnoDB;

CREATE TABLE photos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  session_id INT NOT NULL,
  file_path VARCHAR(255) NOT NULL UNIQUE,
  photo_type ENUM('asli','edit','strip') NOT NULL DEFAULT 'asli',
  taken_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE transactions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  session_id INT NOT NULL UNIQUE,
  amount DECIMAL(10,2) NOT NULL CHECK (amount >= 0),
  method ENUM('Cash','QRIS','Transfer') NOT NULL,
  status ENUM('belum_bayar','lunas','batal') NOT NULL DEFAULT 'belum_bayar',
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (session_id) REFERENCES sessions(id)
) ENGINE=InnoDB;


INSERT INTO users (username, password_hash, full_name) VALUES
  ('admin', 'pbkdf2_sha256$600000$22aa1b6b32c4e9660ee9aa6e001bc1bf$b8e14483074abdf6f43d9a841c9776ad67b77a5d23569a175295b9ecb5523fce', 'Admin 1'),
  ('admin2', 'pbkdf2_sha256$600000$06058057214901bfc1f211d005def435$fa21702a3bb3f436d4b50b434c0e899921110484f76a0e03b01e5f39cb793ad4', 'Admin 2'),
  ('admin3', 'pbkdf2_sha256$600000$59b4be80d9cdbabc43e4fcaf456c7f51$cea894bc7274b62de5bad944678a20755410aaa4312cc42b0bbc67ab556cbb14', 'Admin 3'),
  ('admin4', 'pbkdf2_sha256$600000$4367bb261954faf0ec59d05240681058$75ee49cac993b6a2b136291a361d2264b0277440cd840774117ed69809477ab6', 'Admin 4'),
  ('admin5', 'pbkdf2_sha256$600000$3f821ff17f398b6d60bdbfda6fc21b8e$e5d82b4625849fcf4a9cff9ec59e7ec4688acd12016808fe204eb186067e5ab1', 'Admin 5'),
  ('admin6', 'pbkdf2_sha256$600000$00655790a6d809ac7b8e18dcd3a15882$dd9ba28bd8a0e5ae0d3c144dbd94ac322f31cc51f7a7b1c60fed20630eb9f0b5', 'Admin 6'),
  ('admin7', 'pbkdf2_sha256$600000$d629bc0b2882c0cf20585a0656ff2ae9$ffa4a88c253cd4918c9880fb2c28c1eee521fd3de4026803c26375a45e809486', 'Admin 7'),
  ('admin8', 'pbkdf2_sha256$600000$af3bcd442b895de3ea482aca3808dbc4$fa69ff57b0a0eeaeaab55620aae19d0b9bbd29b3b11d42e85aafa61d1e42660a', 'Admin 8'),
  ('admin9', 'pbkdf2_sha256$600000$81fe922d59f37a62b29a58b3472d5240$64d1496325fc1311763e6abd773d4c715a499d646d4882bc762e6af3a8d66a83', 'Admin 9'),
  ('admin10', 'pbkdf2_sha256$600000$06afd4b970ea370e2de720dd8d478940$994511d7ff8affd775e6b2bfebe0d961668b7637495951a3ce34295a3a8d93ff', 'Admin 10');

INSERT INTO customers (name, phone) VALUES
  ('Ayu Lestari', '081200000000'),
  ('Budi Santoso', '081200000001'),
  ('Citra Dewi', '081200000002'),
  ('Dimas Pratama', '081200000003'),
  ('Eka Putri', '081200000004'),
  ('Fajar Nugraha', '081200000005'),
  ('Gita Maharani', '081200000006'),
  ('Hendra Wijaya', '081200000007'),
  ('Intan Permata', '081200000008'),
  ('Joko Susilo', '081200000009');

INSERT INTO packages (name, price, max_photos) VALUES
  ('Basic Package', 25000, 4),
  ('Standard Package', 40000, 6),
  ('Premium Package', 65000, 10),
  ('Couple Package', 45000, 6),
  ('Family Package', 75000, 8),
  ('Group Package', 90000, 10),
  ('Student Package', 20000, 4),
  ('Birthday Package', 80000, 8),
  ('Graduation Package', 85000, 8),
  ('Wedding Package', 150000, 20);

INSERT INTO templates (name, frame_count, background_color, decoration) VALUES
  ('Polos', 1, '#FFFFFF', NULL),
  ('Klasik', 2, '#F5F0E1', NULL),
  ('Pastel', 3, '#FFD6E0', NULL),
  ('Retro', 4, '#E9C46A', NULL),
  ('Monokrom', 4, '#222222', NULL),
  ('Bunga', 3, '#FDE2E4', NULL),
  ('Pesta', 2, '#BDE0FE', NULL),
  ('Wisuda', 1, '#1D3557', NULL),
  ('Natal', 4, '#2D6A4F', NULL),
  ('Bali', 3, '#F4A261', NULL);

INSERT INTO sessions (customer_id, package_id, template_id, user_id, photo_count, status, session_date) VALUES
  (1, 1, 1, 1, 1, 'selesai', '2026-11-10 14:00:00'),
  (2, 2, 2, 1, 2, 'selesai', '2026-11-15 14:00:00'),
  (3, 3, 3, 1, 3, 'selesai', '2026-11-22 14:00:00'),
  (4, 1, 4, 1, 4, 'selesai', '2026-11-28 14:00:00'),
  (5, 2, 5, 1, 4, 'selesai', '2026-12-01 14:00:00'),
  (6, 3, 6, 1, 3, 'selesai', '2026-12-02 14:00:00'),
  (7, 1, 7, 1, 2, 'selesai', '2026-12-03 14:00:00'),
  (8, 2, 8, 1, 1, 'selesai', '2026-12-05 14:00:00'),
  (9, 1, 9, 1, 4, 'selesai', '2026-12-06 14:00:00'),
  (10, 3, 10, 1, 3, 'selesai', '2026-12-07 14:00:00');

INSERT INTO photos (session_id, file_path) VALUES
  (1, 'storage/photos/sample_1.jpg'),
  (2, 'storage/photos/sample_2.jpg'),
  (3, 'storage/photos/sample_3.jpg'),
  (4, 'storage/photos/sample_4.jpg'),
  (5, 'storage/photos/sample_5.jpg'),
  (6, 'storage/photos/sample_6.jpg'),
  (7, 'storage/photos/sample_7.jpg'),
  (8, 'storage/photos/sample_8.jpg'),
  (9, 'storage/photos/sample_9.jpg'),
  (10, 'storage/photos/sample_10.jpg');

INSERT INTO transactions (session_id, amount, method, status, created_at) VALUES
  (1, 25000, 'Cash', 'lunas', '2026-11-10 14:30:00'),
  (2, 40000, 'QRIS', 'lunas', '2026-11-15 14:30:00'),
  (3, 65000, 'Transfer', 'lunas', '2026-11-22 14:30:00'),
  (4, 25000, 'Cash', 'lunas', '2026-11-28 14:30:00'),
  (5, 40000, 'QRIS', 'lunas', '2026-12-01 14:30:00'),
  (6, 65000, 'Transfer', 'lunas', '2026-12-02 14:30:00'),
  (7, 25000, 'Cash', 'lunas', '2026-12-03 14:30:00'),
  (8, 40000, 'QRIS', 'lunas', '2026-12-05 14:30:00'),
  (9, 25000, 'Transfer', 'lunas', '2026-12-06 14:30:00'),
  (10, 65000, 'Cash', 'lunas', '2026-12-07 14:30:00');

