# 🔐 Aplikasi CRUD dengan Enkripsi XOR Stream Cipher

**Tugas Sesi 6: Implementasi Kriptografi**

---

## 📖 Deskripsi Proyek

Proyek ini adalah implementasi aplikasi **CRUD (Create, Read, Update, Delete)** pada database MySQL yang mengintegrasikan **kriptografi simetris Stream XOR Cipher**. Setiap data sensitif yang disimpan ke database akan dienkripsi terlebih dahulu menggunakan XOR cipher, dan otomatis didekripsi ketika data dibaca dari database.

**Dibuat:** 2025  
**Bahasa:** Python 3  
**Database:** MySQL  
**Enkripsi:** XOR Stream Cipher

---

## 🎯 Tujuan Pembelajaran

Proyek ini dibuat untuk memahami:
- Cara kerja kriptografi simetris, khususnya Stream XOR Cipher
- Implementasi enkripsi/dekripsi dalam aplikasi real-world
- Operasi CRUD pada database MySQL
- Praktik keamanan data dalam aplikasi database
- Integrasi berbagai komponen: Python, MySQL, dan kriptografi

---

## 🔐 Apa itu XOR Stream Cipher?

**XOR (Exclusive OR)** adalah operasi logika yang menghasilkan nilai 1 jika kedua bit berbeda, dan 0 jika kedua bit sama. Stream cipher XOR bekerja dengan cara meng-XOR setiap byte data dengan byte kunci secara berurutan.

### Contoh Sederhana:
```
Karakter 'A' dalam binary: 01000001
Kunci 'K' dalam binary:    01001011
────────────────────────────────────
Hasil XOR:                 00001010 (karakter terenkripsi)

Untuk dekripsi, XOR lagi dengan kunci yang sama:
Hasil XOR:                 00001010
Kunci 'K':                 01001011
────────────────────────────────────
Hasil:                     01000001 (kembali ke 'A')
```

### Keunggulan XOR Cipher:
- ✅ Sangat cepat dalam komputasi
- ✅ Enkripsi dan dekripsi menggunakan operasi yang sama
- ✅ Sederhana untuk dipahami dan diimplementasikan

### Kelemahan:
- ⚠️ Tidak aman jika kunci lebih pendek dari data dan digunakan berulang
- ⚠️ Rentan terhadap frequency analysis jika tidak diimplementasikan dengan baik

### Solusi dalam proyek ini:
- Menggunakan SHA-256 hash dari kunci untuk mendapatkan kunci dengan panjang tetap (32 bytes)
- Memberikan entropy yang baik pada kunci

---

## 📁 Struktur Proyek

```
crud-xor-encryption/
│
├── main.py                 # Aplikasi utama dengan CLI interaktif
├── database.py             # Manajemen database dan operasi CRUD
├── crypto_xor.py           # Implementasi XOR Stream Cipher
├── config.py               # Konfigurasi database dan aplikasi
├── requirements.txt        # Dependencies Python
├── database_dump.sql       # SQL dump untuk membuat database
├── test_encryption.py      # Script testing enkripsi
├── .gitignore              # File ignore untuk Git
├── QUICKSTART.md           # Panduan cepat
└── README.md               # Dokumentasi lengkap (file ini)
```

### Penjelasan Setiap File:

| File | Fungsi |
|------|--------|
| `crypto_xor.py` | Implementasi algoritma XOR cipher dengan SHA-256 hashing |
| `database.py` | Class DatabaseManager untuk operasi CRUD dengan enkripsi otomatis |
| `config.py` | Konfigurasi koneksi database dan kunci enkripsi |
| `main.py` | Aplikasi CLI interaktif dengan menu lengkap |
| `requirements.txt` | Daftar library Python yang diperlukan |
| `database_dump.sql` | SQL untuk membuat database dan tabel |
| `test_encryption.py` | Script untuk testing implementasi cipher |

---

## 🛠️ Panduan Instalasi Lengkap

### A. Instalasi MySQL Server

#### Untuk Windows:

1. **Download MySQL Installer:**
   - Buka: https://dev.mysql.com/downloads/installer/
   - Pilih "MySQL Installer for Windows"
   - Download versi "mysql-installer-web-community"

2. **Jalankan Installer:**
   - Double-click file installer
   - Pilih "Custom" installation
   - Pilih komponen: MySQL Server + MySQL Workbench
   - Klik "Next"

3. **Konfigurasi MySQL Server:**
   - Config Type: Development Computer
   - Port: 3306 (default)
   - Set password untuk root user (ingat password ini!)
   - Centang "Start MySQL Server at System Startup"
   - Klik "Execute" dan tunggu selesai

4. **Verifikasi:**
   ```bash
   mysql --version
   mysql -u root -p
   ```

#### Untuk Mac:

```bash
# Install Homebrew (jika belum ada)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install MySQL
brew install mysql

# Start MySQL
brew services start mysql

# Secure installation
mysql_secure_installation
```

#### Untuk Linux (Ubuntu/Debian):

```bash
# Update package list
sudo apt update

# Install MySQL Server
sudo apt install mysql-server

# Start MySQL
sudo systemctl start mysql
sudo systemctl enable mysql

# Secure installation
sudo mysql_secure_installation
```

---

### B. Instalasi Python

#### Untuk Windows:

1. Download dari https://www.python.org/downloads/
2. Jalankan installer
3. **PENTING:** Centang "Add Python to PATH"
4. Klik "Install Now"

#### Untuk Mac/Linux:

```bash
# Mac (dengan Homebrew)
brew install python

# Linux
sudo apt install python3 python3-pip
```

#### Verifikasi:
```bash
python --version    # atau python3 --version
pip --version       # atau pip3 --version
```

---

### C. Setup Proyek

#### 1. Download/Extract Proyek

Jika dari GitHub:
```bash
git clone https://github.com/username/crud-xor-encryption.git
cd crud-xor-encryption
```

Atau extract dari file ZIP ke folder tertentu.

#### 2. Install Dependencies Python

```bash
# Windows
pip install -r requirements.txt

# Mac/Linux
pip3 install -r requirements.txt
```

#### 3. Setup Database MySQL

**Login ke MySQL:**
```bash
mysql -u root -p
```

**Jalankan SQL dump:**
```sql
source /path/to/database_dump.sql
```

Atau copy-paste isi file `database_dump.sql` ke MySQL prompt.

**Verifikasi:**
```sql
SHOW DATABASES;
USE crud_xor_db;
SHOW TABLES;
```

#### 4. Konfigurasi Aplikasi

Edit file `config.py`:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'PASSWORD_MYSQL_ANDA',  # <-- GANTI INI!
    'database': 'crud_xor_db',
    'port': 3306
}

ENCRYPTION_KEY = "MySecretKey2025!@#$"  # Kunci enkripsi
```

---

## 🚀 Cara Menjalankan Aplikasi

### 1. Buka Terminal/Command Prompt

### 2. Navigate ke folder proyek:
```bash
cd /path/to/crud-xor-encryption
```

### 3. Jalankan aplikasi:
```bash
python main.py
```

### 4. Tampilan Menu:

```
======================================================================
               APLIKASI CRUD DENGAN ENKRIPSI XOR
                    Database: MySQL | Cipher: XOR
======================================================================

🔌 Menghubungkan ke database...
✓ Berhasil terhubung ke MySQL Server versi 8.x.x
✓ Database aktif: crud_xor_db
✓ Tabel 'users' berhasil dibuat atau sudah ada

📋 MENU UTAMA:
  1. Tambah User Baru (CREATE)
  2. Lihat Semua User (READ)
  3. Cari User Berdasarkan ID (READ)
  4. Update Data User (UPDATE)
  5. Hapus User (DELETE)
  6. Lihat Statistik Database
  7. Demo Enkripsi/Dekripsi
  0. Keluar
----------------------------------------------------------------------
Pilih menu (0-7):
```

---

## 📚 Penjelasan Fitur-Fitur Aplikasi

### 1. ➕ Tambah User Baru (CREATE)

Menambahkan user baru dengan enkripsi otomatis.

**Contoh penggunaan:**
```
➕ TAMBAH USER BARU
======================================================================
Nama Lengkap: Junior Dany Wibisono
Email: junior@email.com
No. Telepon: 081234567890
Alamat Lengkap: Jl. Merdeka No. 17, Sidoarjo

📝 Data yang akan ditambahkan:
  Nama       : Junior Dany Wibisono
  Email      : junior@email.com
  No. Telepon: 081234567890
  Alamat     : Jl. Merdeka No. 17, Sidoarjo

❓ Simpan data ini? (y/n): y

✅ User berhasil ditambahkan dengan ID: 1

🔐 PERBANDINGAN DATA:
  Nama (Original)  : Junior Dany Wibisono
  Nama (Encrypted) : R1YwBgEBfmU3DwoJDgs=...
```

### 2. 📖 Lihat Semua User (READ)

Menampilkan semua user dalam bentuk tabel.

```
+----+----------------------+------------------+--------------+---------------------------+---------------------+
| ID | Nama                 | Email            | No. Telepon  | Alamat                    | Dibuat Pada         |
+====+======================+==================+==============+===========================+=====================+
|  1 | Junior Dany Wibisono | junior@email.com | 081234567890 | Jl. Merdeka No. 17, Si... | 2025-01-15 10:30:00 |
|  2 | Budi Santoso         | budi@email.com   | 082345678901 | Jl. Sudirman No. 456...   | 2025-01-15 10:31:00 |
+----+----------------------+------------------+--------------+---------------------------+---------------------+
📊 Total: 2 user
```

### 3. 🔍 Cari User Berdasarkan ID (READ)

Melihat detail lengkap satu user termasuk data terenkripsi.

### 4. ✏️ Update Data User (UPDATE)

Mengubah data user dengan enkripsi otomatis untuk field yang diubah.

### 5. 🗑️ Hapus User (DELETE)

Menghapus user dengan konfirmasi keamanan (ketik 'HAPUS').

### 6. 📊 Statistik Database

Menampilkan total user, record pertama, dan record terakhir.

### 7. 🔐 Demo Enkripsi/Dekripsi

Fitur pembelajaran untuk memahami cara kerja XOR cipher.

```
🔐 DEMO ENKRIPSI/DEKRIPSI XOR
======================================================================

Masukkan teks yang akan dienkripsi: Hello World!

======================================================================
HASIL ENKRIPSI/DEKRIPSI:
======================================================================
Teks Original  : Hello World!
Teks Encrypted : RwMxHVhRZWZqBBoNLg==
Teks Decrypted : Hello World!

Verifikasi     : ✅ SUKSES

💡 PENJELASAN:
   - Enkripsi menggunakan XOR (Exclusive OR) cipher
   - Setiap byte data di-XOR dengan byte kunci
   - Hasil enkripsi di-encode ke Base64 untuk penyimpanan
   - Dekripsi adalah proses kebalikan yang menghasilkan data asli
```

---

## 🧪 Testing

Jalankan script testing untuk memverifikasi implementasi:

```bash
python test_encryption.py
```

Output yang diharapkan:
```
======================================================================
  MENJALANKAN SEMUA TEST UNTUK XOR CIPHER
======================================================================

TEST 1: Enkripsi dan Dekripsi Dasar
...
✅ Semua test BERHASIL!

======================================================================
  TEST SUMMARY
======================================================================
  Basic Encryption/Decryption       ✅ PASS
  Different Keys                    ✅ PASS
  Empty String                      ✅ PASS
  Unicode Characters                ✅ PASS
  Long Text                         ✅ PASS
======================================================================
  Total: 5/5 tests passed (100.0%)
======================================================================

🎉 SEMUA TEST BERHASIL! XOR Cipher implementation bekerja dengan sempurna.
```

---

## 🔧 Troubleshooting

### Problem 1: "MySQL connection error"

**Penyebab:** MySQL tidak berjalan atau password salah

**Solusi:**
```bash
# Cek MySQL berjalan
# Windows: Services.msc → MySQL80
# Mac: brew services list
# Linux: sudo systemctl status mysql

# Start MySQL jika belum jalan
net start MySQL80           # Windows
brew services start mysql   # Mac
sudo systemctl start mysql  # Linux
```

### Problem 2: "ModuleNotFoundError"

**Solusi:**
```bash
pip install -r requirements.txt
# atau
pip install mysql-connector-python tabulate
```

### Problem 3: "Access denied for user 'root'"

**Solusi:** Pastikan password di `config.py` benar

### Problem 4: "Table doesn't exist"

**Solusi:**
```bash
mysql -u root -p
source /path/to/database_dump.sql
```

---

## 🔒 Keamanan dan Best Practices

### 1. Jangan Hardcode Password di Production

Gunakan environment variables:
```python
import os
DB_CONFIG = {
    'password': os.getenv('DB_PASSWORD')
}
ENCRYPTION_KEY = os.getenv('ENCRYPTION_KEY')
```

### 2. Backup Kunci Enkripsi

⚠️ Jika kunci hilang, data tidak bisa didekripsi!

### 3. Gunakan .gitignore

Jangan commit file dengan password ke repository.

---

## 📊 Contoh Data untuk Testing

Setelah aplikasi berjalan, tambahkan data berikut melalui menu 1:

**User 1:**
```
Nama Lengkap: Junior Dany Wibisono
Email: junior@email.com
No. Telepon: 081234567890
Alamat Lengkap: Jl. Merdeka No. 17, Sidoarjo
```

**User 2:**
```
Nama Lengkap: Budi Santoso
Email: budi@email.com
No. Telepon: 082345678901
Alamat Lengkap: Jl. Sudirman No. 456, Bandung
```

**User 3:**
```
Nama Lengkap: Siti Rahayu
Email: siti@email.com
No. Telepon: 083456789012
Alamat Lengkap: Jl. Gatot Subroto No. 789, Surabaya
```

---

## 📖 Referensi

- Python Documentation: https://docs.python.org/3/
- MySQL Documentation: https://dev.mysql.com/doc/
- mysql-connector-python: https://dev.mysql.com/doc/connector-python/en/

---

## ❓ FAQ

**Q: Apakah XOR cipher aman untuk production?**  
A: Tidak. XOR cipher cocok untuk pembelajaran. Untuk production, gunakan AES-256.

**Q: Bisa ganti MySQL dengan database lain?**  
A: Ya, tinggal ganti library connector.

**Q: Apa yang terjadi jika kunci enkripsi berubah?**  
A: Data lama tidak bisa didekripsi. Kunci harus konsisten.

---

## 📝 Lisensi

Proyek ini dibuat untuk tujuan pembelajaran (Tugas Sesi 6: Implementasi Kriptografi).

---

**🎉 Selamat! Anda sudah siap menggunakan aplikasi CRUD dengan enkripsi XOR!**

Jika ada pertanyaan, silakan baca dokumentasi ini atau jalankan menu 7 (Demo Enkripsi/Dekripsi) untuk pemahaman lebih lanjut.

Happy Coding! 🚀
