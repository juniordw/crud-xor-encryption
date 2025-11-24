-- ============================================================================
-- DATABASE DUMP: CRUD dengan Enkripsi XOR
-- ============================================================================
-- File ini berisi struktur database dan sample data untuk aplikasi CRUD
-- dengan enkripsi XOR Stream Cipher
-- 
-- Dibuat: 2025
-- Author: Junior Dany Wibisono
-- 
-- Cara menggunakan:
-- 1. Buka MySQL Command Line atau MySQL Workbench
-- 2. Jalankan perintah: source /path/to/database_dump.sql
--    atau copy-paste isi file ini ke MySQL client
-- ============================================================================

-- Buat database baru
CREATE DATABASE IF NOT EXISTS crud_xor_db
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

-- Gunakan database yang baru dibuat
USE crud_xor_db;

-- Hapus tabel jika sudah ada (untuk fresh start)
DROP TABLE IF EXISTS users;

-- Buat tabel users
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY COMMENT 'ID unik untuk setiap user',
    nama TEXT NOT NULL COMMENT 'Nama lengkap user (terenkripsi dengan XOR)',
    email TEXT NOT NULL COMMENT 'Email user (terenkripsi dengan XOR)',
    no_telepon TEXT NOT NULL COMMENT 'Nomor telepon user (terenkripsi dengan XOR)',
    alamat TEXT NOT NULL COMMENT 'Alamat lengkap user (terenkripsi dengan XOR)',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Waktu pembuatan record',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Waktu update terakhir'
) ENGINE=InnoDB 
DEFAULT CHARSET=utf8mb4 
COLLATE=utf8mb4_unicode_ci
COMMENT='Tabel users dengan enkripsi XOR pada semua field data sensitif';

-- Tambahkan index untuk performa (opsional, karena field terenkripsi)
ALTER TABLE users ADD INDEX idx_created_at (created_at);

-- ============================================================================
-- CATATAN PENTING TENTANG SAMPLE DATA
-- ============================================================================
-- Karena kunci enkripsi bisa berbeda-beda, sample data terenkripsi tidak
-- disertakan dalam dump ini. Anda perlu menambahkan data melalui aplikasi
-- setelah instalasi selesai.
-- 
-- Contoh data yang bisa ditambahkan melalui aplikasi:
-- 
-- User 1: Junior Dany Wibisono
--   - Email: junior@email.com
--   - No. Telepon: 081234567890
--   - Alamat: Jl. Merdeka No. 17, Sidoarjo
--
-- User 2: Budi Santoso
--   - Email: budi@email.com
--   - No. Telepon: 082345678901
--   - Alamat: Jl. Sudirman No. 456, Bandung
--
-- User 3: Siti Rahayu
--   - Email: siti@email.com
--   - No. Telepon: 083456789012
--   - Alamat: Jl. Gatot Subroto No. 789, Surabaya
-- ============================================================================

-- ============================================================================
-- INFORMASI TAMBAHAN
-- ============================================================================
-- Struktur enkripsi:
-- 1. Data asli (plaintext) di-encode UTF-8 menjadi bytes
-- 2. Bytes di-XOR dengan kunci yang di-hash menggunakan SHA-256
-- 3. Hasil XOR di-encode ke Base64 untuk disimpan sebagai TEXT
-- 
-- Keamanan:
-- - Semua field data sensitif terenkripsi
-- - Hanya aplikasi dengan kunci yang benar yang bisa dekripsi
-- - Perubahan 1 karakter pada kunci akan menghasilkan data yang berbeda total
-- 
-- PENTING:
-- - Backup kunci enkripsi dengan aman!
-- - Jangan commit kunci ke version control sistem
-- - Gunakan environment variables untuk production
-- ============================================================================

-- Tampilkan informasi tabel
SHOW CREATE TABLE users;

-- Selesai
SELECT '✓ Database dan tabel berhasil dibuat!' as status;
SELECT 'Silakan tambahkan data melalui aplikasi (python main.py)' as info;
