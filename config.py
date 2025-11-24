"""
Konfigurasi Database MySQL
===========================
File ini berisi konfigurasi untuk koneksi ke database MySQL.
Anda dapat menyesuaikan nilai-nilai ini sesuai dengan konfigurasi MySQL Anda.
"""

# Konfigurasi koneksi database
DB_CONFIG = {
    'host': 'localhost',        # Alamat server MySQL (gunakan 'localhost' jika MySQL di komputer yang sama)
    'user': 'root',              # Username MySQL Anda
    'password': 'password123',      # Password MySQL Anda (ganti dengan password yang benar)
    'database': 'crud_xor_db',   # Nama database yang akan digunakan
    'port': 3306                 # Port MySQL (default: 3306)
}

# Kunci enkripsi untuk XOR Cipher
# PENTING: Dalam aplikasi production, simpan kunci ini di environment variable atau file terpisah yang tidak di-commit ke repository
ENCRYPTION_KEY = "MySecretKey2025!@#$"

# Pengaturan aplikasi
APP_CONFIG = {
    'show_encrypted_data': True,  # Tampilkan data terenkripsi saat membaca dari database
    'verbose': True                # Tampilkan pesan detail saat operasi database
}
