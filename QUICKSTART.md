# Quick Start Guide

Panduan singkat untuk menjalankan aplikasi CRUD dengan Enkripsi XOR.

**Dibuat: 2025**

## Prerequisites

Pastikan sudah terinstall:
- Python 3.7+ 
- MySQL Server 5.7+ atau MySQL 8.x
- pip (Python package manager)

## Langkah Cepat

### 1. Setup Database

```bash
# Login ke MySQL
mysql -u root -p

# Di MySQL prompt, jalankan:
source /path/to/database_dump.sql

# Atau import manual:
CREATE DATABASE crud_xor_db;
USE crud_xor_db;
# Copy-paste isi database_dump.sql
```

### 2. Install Dependencies

```bash
# Navigate ke folder proyek
cd crud-xor-encryption

# Install dependencies
pip install -r requirements.txt
```

### 3. Konfigurasi

Edit `config.py`:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',  # Ganti dengan password MySQL Anda
    'database': 'crud_xor_db',
    'port': 3306
}
```

### 4. Jalankan Aplikasi

```bash
python main.py
```

### 5. Test (Opsional)

```bash
# Test enkripsi/dekripsi
python test_encryption.py
```

## Struktur Menu

```
1. Tambah User Baru (CREATE)
2. Lihat Semua User (READ)
3. Cari User Berdasarkan ID (READ)
4. Update Data User (UPDATE)
5. Hapus User (DELETE)
6. Lihat Statistik Database
7. Demo Enkripsi/Dekripsi
0. Keluar
```

## Contoh Data untuk Testing

Setelah aplikasi berjalan, coba tambahkan data berikut:

**User 1:**
```
➕ TAMBAH USER BARU
Nama Lengkap: Junior Dany Wibisono
Email: junior@email.com
No. Telepon: 081234567890
Alamat Lengkap: Jl. Merdeka No. 17, Sidoarjo
```

**User 2:**
```
➕ TAMBAH USER BARU
Nama Lengkap: Budi Santoso
Email: budi@email.com
No. Telepon: 082345678901
Alamat Lengkap: Jl. Sudirman No. 456, Bandung
```

## Troubleshooting Cepat

**Problem:** MySQL connection error  
**Solusi:** Cek apakah MySQL berjalan dan password di config.py benar

**Problem:** ModuleNotFoundError  
**Solusi:** `pip install -r requirements.txt`

**Problem:** Table doesn't exist  
**Solusi:** Jalankan database_dump.sql atau biarkan aplikasi create table otomatis

## Next Steps

Baca README.md untuk panduan lengkap dan detail tentang:
- Cara kerja XOR cipher
- Penjelasan kode detail
- Best practices keamanan
- Troubleshooting lengkap

## File Penting

| File | Deskripsi |
|------|-----------|
| `main.py` | Aplikasi utama dengan menu interaktif |
| `crypto_xor.py` | Implementasi XOR cipher |
| `database.py` | Manajemen database dan CRUD |
| `config.py` | Konfigurasi (edit ini!) |
| `database_dump.sql` | SQL dump untuk setup database |
| `README.md` | Dokumentasi lengkap |
| `test_encryption.py` | Script testing enkripsi |

Selamat mencoba! 🚀
