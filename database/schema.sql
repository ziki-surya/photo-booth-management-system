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
