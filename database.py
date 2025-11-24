"""
Database Manager dengan Enkripsi XOR
=====================================
Module ini menangani semua operasi database (CRUD) dengan enkripsi otomatis.

Fitur:
- Create: Menambah data baru dengan enkripsi otomatis
- Read: Membaca data dengan dekripsi otomatis
- Update: Mengupdate data dengan enkripsi otomatis
- Delete: Menghapus data dari database

Setiap field yang sensitif akan dienkripsi sebelum disimpan ke database
dan otomatis didekripsi saat dibaca dari database.
"""

import mysql.connector
from mysql.connector import Error
from crypto_xor import XORCipher
from config import DB_CONFIG, ENCRYPTION_KEY, APP_CONFIG
from typing import List, Dict, Optional, Tuple


class DatabaseManager:
    """
    Kelas untuk mengelola operasi database dengan enkripsi XOR
    """
    
    def __init__(self):
        """
        Inisialisasi database manager
        - Membuat koneksi ke database
        - Menginisialisasi cipher untuk enkripsi
        """
        self.connection = None
        self.cipher = XORCipher(ENCRYPTION_KEY)
        self.verbose = APP_CONFIG.get('verbose', True)
        
    def connect(self) -> bool:
        """
        Membuat koneksi ke database MySQL
        
        Returns:
            bool: True jika koneksi berhasil, False jika gagal
        """
        try:
            self.connection = mysql.connector.connect(
                host=DB_CONFIG['host'],
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password'],
                database=DB_CONFIG['database'],
                port=DB_CONFIG['port']
            )
            
            if self.connection.is_connected():
                db_info = self.connection.get_server_info()
                if self.verbose:
                    print(f"✓ Berhasil terhubung ke MySQL Server versi {db_info}")
                    print(f"✓ Database aktif: {DB_CONFIG['database']}")
                return True
        except Error as e:
            print(f"✗ Error saat koneksi ke MySQL: {e}")
            return False
    
    def disconnect(self):
        """
        Menutup koneksi database
        """
        if self.connection and self.connection.is_connected():
            self.connection.close()
            if self.verbose:
                print("✓ Koneksi database ditutup")
    
    def create_table(self) -> bool:
        """
        Membuat tabel 'users' jika belum ada
        
        Struktur tabel:
        - id: Primary key, auto increment
        - nama: Nama lengkap (TERENKRIPSI)
        - email: Email (TERENKRIPSI)
        - no_telepon: Nomor telepon (TERENKRIPSI)
        - alamat: Alamat lengkap (TERENKRIPSI)
        - created_at: Timestamp pembuatan record
        - updated_at: Timestamp update terakhir
        
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        try:
            cursor = self.connection.cursor()
            
            # Query untuk membuat tabel
            # TEXT digunakan untuk menyimpan data terenkripsi yang bisa panjang
            create_table_query = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nama TEXT NOT NULL COMMENT 'Data terenkripsi',
                email TEXT NOT NULL COMMENT 'Data terenkripsi',
                no_telepon TEXT NOT NULL COMMENT 'Data terenkripsi',
                alamat TEXT NOT NULL COMMENT 'Data terenkripsi',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            COMMENT='Tabel users dengan enkripsi XOR pada semua field data'
            """
            
            cursor.execute(create_table_query)
            self.connection.commit()
            
            if self.verbose:
                print("✓ Tabel 'users' berhasil dibuat atau sudah ada")
            
            cursor.close()
            return True
            
        except Error as e:
            print(f"✗ Error saat membuat tabel: {e}")
            return False
    
    def create_user(self, nama: str, email: str, no_telepon: str, alamat: str) -> Optional[int]:
        """
        Menambahkan user baru ke database (CREATE operation)
        
        Proses:
        1. Enkripsi semua field data menggunakan XOR cipher
        2. Insert data terenkripsi ke database
        3. Return ID user yang baru dibuat
        
        Args:
            nama: Nama lengkap user
            email: Email user
            no_telepon: Nomor telepon user
            alamat: Alamat lengkap user
            
        Returns:
            Optional[int]: ID user yang baru dibuat, atau None jika gagal
        """
        try:
            cursor = self.connection.cursor()
            
            # Enkripsi semua field sebelum disimpan ke database
            nama_encrypted = self.cipher.encrypt(nama)
            email_encrypted = self.cipher.encrypt(email)
            no_telepon_encrypted = self.cipher.encrypt(no_telepon)
            alamat_encrypted = self.cipher.encrypt(alamat)
            
            # Query INSERT dengan parameter untuk mencegah SQL injection
            insert_query = """
            INSERT INTO users (nama, email, no_telepon, alamat)
            VALUES (%s, %s, %s, %s)
            """
            
            # Data yang akan diinsert (sudah terenkripsi)
            data = (nama_encrypted, email_encrypted, no_telepon_encrypted, alamat_encrypted)
            
            cursor.execute(insert_query, data)
            self.connection.commit()
            
            # Ambil ID yang baru saja dibuat
            user_id = cursor.lastrowid
            
            if self.verbose:
                print(f"\n✓ User berhasil ditambahkan dengan ID: {user_id}")
                print(f"  Nama (original): {nama}")
                print(f"  Nama (encrypted): {nama_encrypted[:50]}...")
            
            cursor.close()
            return user_id
            
        except Error as e:
            print(f"✗ Error saat menambahkan user: {e}")
            return None
    
    def read_all_users(self, show_encrypted: bool = False) -> List[Dict]:
        """
        Membaca semua user dari database (READ operation)
        
        Proses:
        1. Ambil semua data dari database
        2. Dekripsi semua field data
        3. Return list of dictionary
        
        Args:
            show_encrypted: Jika True, tampilkan juga data terenkripsi
            
        Returns:
            List[Dict]: List berisi dictionary data user
        """
        try:
            cursor = self.connection.cursor(dictionary=True)
            
            select_query = "SELECT * FROM users ORDER BY id"
            cursor.execute(select_query)
            
            results = cursor.fetchall()
            
            # Dekripsi data
            decrypted_results = []
            for row in results:
                decrypted_row = {
                    'id': row['id'],
                    'nama': self.cipher.decrypt(row['nama']),
                    'email': self.cipher.decrypt(row['email']),
                    'no_telepon': self.cipher.decrypt(row['no_telepon']),
                    'alamat': self.cipher.decrypt(row['alamat']),
                    'created_at': row['created_at'],
                    'updated_at': row['updated_at']
                }
                
                # Tambahkan data terenkripsi jika diminta
                if show_encrypted or APP_CONFIG.get('show_encrypted_data', False):
                    decrypted_row['nama_encrypted'] = row['nama']
                    decrypted_row['email_encrypted'] = row['email']
                    decrypted_row['no_telepon_encrypted'] = row['no_telepon']
                    decrypted_row['alamat_encrypted'] = row['alamat']
                
                decrypted_results.append(decrypted_row)
            
            cursor.close()
            return decrypted_results
            
        except Error as e:
            print(f"✗ Error saat membaca data: {e}")
            return []
    
    def read_user_by_id(self, user_id: int, show_encrypted: bool = False) -> Optional[Dict]:
        """
        Membaca satu user berdasarkan ID (READ operation)
        
        Args:
            user_id: ID user yang akan dibaca
            show_encrypted: Jika True, tampilkan juga data terenkripsi
            
        Returns:
            Optional[Dict]: Dictionary data user, atau None jika tidak ditemukan
        """
        try:
            cursor = self.connection.cursor(dictionary=True)
            
            select_query = "SELECT * FROM users WHERE id = %s"
            cursor.execute(select_query, (user_id,))
            
            row = cursor.fetchone()
            
            if row:
                decrypted_row = {
                    'id': row['id'],
                    'nama': self.cipher.decrypt(row['nama']),
                    'email': self.cipher.decrypt(row['email']),
                    'no_telepon': self.cipher.decrypt(row['no_telepon']),
                    'alamat': self.cipher.decrypt(row['alamat']),
                    'created_at': row['created_at'],
                    'updated_at': row['updated_at']
                }
                
                if show_encrypted or APP_CONFIG.get('show_encrypted_data', False):
                    decrypted_row['nama_encrypted'] = row['nama']
                    decrypted_row['email_encrypted'] = row['email']
                    decrypted_row['no_telepon_encrypted'] = row['no_telepon']
                    decrypted_row['alamat_encrypted'] = row['alamat']
                
                cursor.close()
                return decrypted_row
            else:
                cursor.close()
                return None
                
        except Error as e:
            print(f"✗ Error saat membaca user: {e}")
            return None
    
    def update_user(self, user_id: int, nama: str = None, email: str = None, 
                   no_telepon: str = None, alamat: str = None) -> bool:
        """
        Mengupdate data user (UPDATE operation)
        
        Proses:
        1. Enkripsi field yang akan diupdate
        2. Update data di database
        3. Return status keberhasilan
        
        Args:
            user_id: ID user yang akan diupdate
            nama: Nama baru (opsional)
            email: Email baru (opsional)
            no_telepon: No telepon baru (opsional)
            alamat: Alamat baru (opsional)
            
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        try:
            # Cek apakah user ada
            existing_user = self.read_user_by_id(user_id)
            if not existing_user:
                print(f"✗ User dengan ID {user_id} tidak ditemukan")
                return False
            
            cursor = self.connection.cursor()
            
            # Build query dan data berdasarkan field yang akan diupdate
            update_fields = []
            data = []
            
            if nama is not None:
                update_fields.append("nama = %s")
                data.append(self.cipher.encrypt(nama))
            
            if email is not None:
                update_fields.append("email = %s")
                data.append(self.cipher.encrypt(email))
            
            if no_telepon is not None:
                update_fields.append("no_telepon = %s")
                data.append(self.cipher.encrypt(no_telepon))
            
            if alamat is not None:
                update_fields.append("alamat = %s")
                data.append(self.cipher.encrypt(alamat))
            
            if not update_fields:
                print("✗ Tidak ada field yang akan diupdate")
                return False
            
            # Tambahkan user_id ke data
            data.append(user_id)
            
            # Build query
            update_query = f"UPDATE users SET {', '.join(update_fields)} WHERE id = %s"
            
            cursor.execute(update_query, tuple(data))
            self.connection.commit()
            
            if cursor.rowcount > 0:
                if self.verbose:
                    print(f"\n✓ User dengan ID {user_id} berhasil diupdate")
                cursor.close()
                return True
            else:
                print(f"✗ Tidak ada perubahan pada user dengan ID {user_id}")
                cursor.close()
                return False
                
        except Error as e:
            print(f"✗ Error saat mengupdate user: {e}")
            return False
    
    def delete_user(self, user_id: int) -> bool:
        """
        Menghapus user dari database (DELETE operation)
        
        Args:
            user_id: ID user yang akan dihapus
            
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        try:
            # Cek apakah user ada
            existing_user = self.read_user_by_id(user_id)
            if not existing_user:
                print(f"✗ User dengan ID {user_id} tidak ditemukan")
                return False
            
            cursor = self.connection.cursor()
            
            delete_query = "DELETE FROM users WHERE id = %s"
            cursor.execute(delete_query, (user_id,))
            self.connection.commit()
            
            if cursor.rowcount > 0:
                if self.verbose:
                    print(f"\n✓ User dengan ID {user_id} berhasil dihapus")
                cursor.close()
                return True
            else:
                cursor.close()
                return False
                
        except Error as e:
            print(f"✗ Error saat menghapus user: {e}")
            return False
    
    def get_statistics(self) -> Dict:
        """
        Mendapatkan statistik database
        
        Returns:
            Dict: Dictionary berisi statistik
        """
        try:
            cursor = self.connection.cursor()
            
            cursor.execute("SELECT COUNT(*) as total FROM users")
            total = cursor.fetchone()[0]
            
            cursor.execute("SELECT MIN(created_at) as earliest FROM users")
            earliest = cursor.fetchone()[0]
            
            cursor.execute("SELECT MAX(created_at) as latest FROM users")
            latest = cursor.fetchone()[0]
            
            cursor.close()
            
            return {
                'total_users': total,
                'earliest_record': earliest,
                'latest_record': latest
            }
            
        except Error as e:
            print(f"✗ Error saat mendapatkan statistik: {e}")
            return {}
