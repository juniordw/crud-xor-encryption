"""
Aplikasi CRUD dengan Enkripsi XOR - Main Application
=====================================================

Aplikasi ini adalah interface utama untuk melakukan operasi CRUD
(Create, Read, Update, Delete) pada database MySQL dengan enkripsi XOR.

Fitur:
1. Menu interaktif untuk kemudahan penggunaan
2. Validasi input
3. Tampilan data yang user-friendly
4. Logging operasi
5. Error handling yang baik

Cara Menjalankan:
    python main.py
"""

import sys
from database import DatabaseManager
from tabulate import tabulate
from datetime import datetime


class CRUDApp:
    """
    Kelas utama untuk aplikasi CRUD
    """
    
    def __init__(self):
        """
        Inisialisasi aplikasi
        """
        self.db = DatabaseManager()
        self.running = True
        
    def print_header(self):
        """
        Menampilkan header aplikasi
        """
        print("\n" + "="*70)
        print(" " * 15 + "APLIKASI CRUD DENGAN ENKRIPSI XOR")
        print(" " * 20 + "Database: MySQL | Cipher: XOR")
        print("="*70)
    
    def print_menu(self):
        """
        Menampilkan menu utama
        """
        print("\n📋 MENU UTAMA:")
        print("  1. Tambah User Baru (CREATE)")
        print("  2. Lihat Semua User (READ)")
        print("  3. Cari User Berdasarkan ID (READ)")
        print("  4. Update Data User (UPDATE)")
        print("  5. Hapus User (DELETE)")
        print("  6. Lihat Statistik Database")
        print("  7. Demo Enkripsi/Dekripsi")
        print("  0. Keluar")
        print("-" * 70)
    
    def get_input(self, prompt: str, required: bool = True) -> str:
        """
        Mendapatkan input dari user dengan validasi
        
        Args:
            prompt: Teks prompt
            required: Apakah input wajib diisi
            
        Returns:
            str: Input dari user
        """
        while True:
            value = input(prompt).strip()
            
            if required and not value:
                print("⚠️  Field ini wajib diisi!")
                continue
            
            return value
    
    def create_user_menu(self):
        """
        Menu untuk menambahkan user baru
        """
        print("\n" + "="*70)
        print("➕ TAMBAH USER BARU")
        print("="*70)
        
        # Input data dari user
        nama = self.get_input("Nama Lengkap: ")
        email = self.get_input("Email: ")
        no_telepon = self.get_input("No. Telepon: ")
        alamat = self.get_input("Alamat Lengkap: ")
        
        # Konfirmasi
        print("\n📝 Data yang akan ditambahkan:")
        print(f"  Nama       : {nama}")
        print(f"  Email      : {email}")
        print(f"  No. Telepon: {no_telepon}")
        print(f"  Alamat     : {alamat}")
        
        confirm = input("\n❓ Simpan data ini? (y/n): ").lower()
        
        if confirm == 'y':
            user_id = self.db.create_user(nama, email, no_telepon, alamat)
            if user_id:
                print(f"\n✅ User berhasil ditambahkan dengan ID: {user_id}")
                
                # Tampilkan perbandingan data asli vs terenkripsi
                user_data = self.db.read_user_by_id(user_id, show_encrypted=True)
                print("\n🔐 PERBANDINGAN DATA:")
                print(f"  Nama (Original)  : {nama}")
                print(f"  Nama (Encrypted) : {user_data['nama_encrypted'][:60]}...")
        else:
            print("\n❌ Data tidak disimpan")
    
    def read_all_users_menu(self):
        """
        Menu untuk melihat semua user
        """
        print("\n" + "="*70)
        print("📖 DAFTAR SEMUA USER")
        print("="*70)
        
        users = self.db.read_all_users(show_encrypted=False)
        
        if not users:
            print("\n⚠️  Tidak ada data user dalam database")
            return
        
        # Persiapkan data untuk tabel
        table_data = []
        for user in users:
            table_data.append([
                user['id'],
                user['nama'],
                user['email'],
                user['no_telepon'],
                user['alamat'][:30] + "..." if len(user['alamat']) > 30 else user['alamat'],
                user['created_at'].strftime("%Y-%m-%d %H:%M:%S")
            ])
        
        # Tampilkan dalam bentuk tabel
        headers = ["ID", "Nama", "Email", "No. Telepon", "Alamat", "Dibuat Pada"]
        print("\n" + tabulate(table_data, headers=headers, tablefmt="grid"))
        print(f"\n📊 Total: {len(users)} user")
        
        # Tanya apakah ingin melihat data terenkripsi
        show_enc = input("\n❓ Lihat data terenkripsi? (y/n): ").lower()
        if show_enc == 'y':
            self.show_encrypted_comparison(users[0]['id'] if users else None)
    
    def read_user_by_id_menu(self):
        """
        Menu untuk mencari user berdasarkan ID
        """
        print("\n" + "="*70)
        print("🔍 CARI USER BERDASARKAN ID")
        print("="*70)
        
        try:
            user_id = int(self.get_input("Masukkan ID User: "))
        except ValueError:
            print("❌ ID harus berupa angka!")
            return
        
        user = self.db.read_user_by_id(user_id, show_encrypted=True)
        
        if not user:
            print(f"\n⚠️  User dengan ID {user_id} tidak ditemukan")
            return
        
        # Tampilkan detail user
        print("\n" + "="*70)
        print(f"👤 DETAIL USER (ID: {user['id']})")
        print("="*70)
        print(f"Nama         : {user['nama']}")
        print(f"Email        : {user['email']}")
        print(f"No. Telepon  : {user['no_telepon']}")
        print(f"Alamat       : {user['alamat']}")
        print(f"Dibuat Pada  : {user['created_at']}")
        print(f"Update Terakhir: {user['updated_at']}")
        
        print("\n" + "="*70)
        print("🔐 DATA TERENKRIPSI (seperti yang disimpan di database):")
        print("="*70)
        print(f"Nama (Encrypted)       : {user['nama_encrypted']}")
        print(f"Email (Encrypted)      : {user['email_encrypted']}")
        print(f"No. Telepon (Encrypted): {user['no_telepon_encrypted']}")
        print(f"Alamat (Encrypted)     : {user['alamat_encrypted'][:80]}...")
    
    def update_user_menu(self):
        """
        Menu untuk mengupdate user
        """
        print("\n" + "="*70)
        print("✏️  UPDATE DATA USER")
        print("="*70)
        
        try:
            user_id = int(self.get_input("Masukkan ID User yang akan diupdate: "))
        except ValueError:
            print("❌ ID harus berupa angka!")
            return
        
        # Tampilkan data user saat ini
        user = self.db.read_user_by_id(user_id)
        
        if not user:
            print(f"\n⚠️  User dengan ID {user_id} tidak ditemukan")
            return
        
        print("\n📋 Data user saat ini:")
        print(f"  Nama       : {user['nama']}")
        print(f"  Email      : {user['email']}")
        print(f"  No. Telepon: {user['no_telepon']}")
        print(f"  Alamat     : {user['alamat']}")
        
        print("\n💡 Tips: Kosongkan field jika tidak ingin mengubah data tersebut")
        
        # Input data baru
        nama = self.get_input("Nama Baru (Enter untuk skip): ", required=False)
        email = self.get_input("Email Baru (Enter untuk skip): ", required=False)
        no_telepon = self.get_input("No. Telepon Baru (Enter untuk skip): ", required=False)
        alamat = self.get_input("Alamat Baru (Enter untuk skip): ", required=False)
        
        # Cek apakah ada perubahan
        if not any([nama, email, no_telepon, alamat]):
            print("\n⚠️  Tidak ada data yang diubah")
            return
        
        # Konfirmasi
        confirm = input("\n❓ Update data ini? (y/n): ").lower()
        
        if confirm == 'y':
            success = self.db.update_user(
                user_id,
                nama if nama else None,
                email if email else None,
                no_telepon if no_telepon else None,
                alamat if alamat else None
            )
            
            if success:
                print("\n✅ Data user berhasil diupdate!")
                
                # Tampilkan data terbaru
                updated_user = self.db.read_user_by_id(user_id)
                print("\n📋 Data terbaru:")
                print(f"  Nama       : {updated_user['nama']}")
                print(f"  Email      : {updated_user['email']}")
                print(f"  No. Telepon: {updated_user['no_telepon']}")
                print(f"  Alamat     : {updated_user['alamat']}")
        else:
            print("\n❌ Update dibatalkan")
    
    def delete_user_menu(self):
        """
        Menu untuk menghapus user
        """
        print("\n" + "="*70)
        print("🗑️  HAPUS USER")
        print("="*70)
        
        try:
            user_id = int(self.get_input("Masukkan ID User yang akan dihapus: "))
        except ValueError:
            print("❌ ID harus berupa angka!")
            return
        
        # Tampilkan data user yang akan dihapus
        user = self.db.read_user_by_id(user_id)
        
        if not user:
            print(f"\n⚠️  User dengan ID {user_id} tidak ditemukan")
            return
        
        print("\n⚠️  User yang akan dihapus:")
        print(f"  ID         : {user['id']}")
        print(f"  Nama       : {user['nama']}")
        print(f"  Email      : {user['email']}")
        print(f"  No. Telepon: {user['no_telepon']}")
        
        # Konfirmasi (double check)
        print("\n🚨 PERHATIAN: Data yang dihapus tidak dapat dikembalikan!")
        confirm = input("❓ Yakin ingin menghapus user ini? (ketik 'HAPUS' untuk konfirmasi): ")
        
        if confirm == 'HAPUS':
            success = self.db.delete_user(user_id)
            if success:
                print("\n✅ User berhasil dihapus dari database")
        else:
            print("\n❌ Penghapusan dibatalkan")
    
    def statistics_menu(self):
        """
        Menu untuk melihat statistik database
        """
        print("\n" + "="*70)
        print("📊 STATISTIK DATABASE")
        print("="*70)
        
        stats = self.db.get_statistics()
        
        print(f"\n📈 Total User      : {stats['total_users']}")
        print(f"📅 Record Pertama  : {stats['earliest_record'] if stats['earliest_record'] else 'N/A'}")
        print(f"📅 Record Terakhir : {stats['latest_record'] if stats['latest_record'] else 'N/A'}")
    
    def demo_encryption_menu(self):
        """
        Menu demo enkripsi/dekripsi untuk pemahaman
        """
        print("\n" + "="*70)
        print("🔐 DEMO ENKRIPSI/DEKRIPSI XOR")
        print("="*70)
        
        text = self.get_input("\nMasukkan teks yang akan dienkripsi: ")
        
        encrypted = self.db.cipher.encrypt(text)
        decrypted = self.db.cipher.decrypt(encrypted)
        
        print("\n" + "="*70)
        print("HASIL ENKRIPSI/DEKRIPSI:")
        print("="*70)
        print(f"Teks Original  : {text}")
        print(f"Teks Encrypted : {encrypted}")
        print(f"Teks Decrypted : {decrypted}")
        print(f"\nVerifikasi     : {'✅ SUKSES' if text == decrypted else '❌ GAGAL'}")
        
        # Penjelasan teknis
        print("\n💡 PENJELASAN:")
        print("   - Enkripsi menggunakan XOR (Exclusive OR) cipher")
        print("   - Setiap byte data di-XOR dengan byte kunci")
        print("   - Hasil enkripsi di-encode ke Base64 untuk penyimpanan")
        print("   - Dekripsi adalah proses kebalikan yang menghasilkan data asli")
    
    def show_encrypted_comparison(self, user_id: int):
        """
        Menampilkan perbandingan data asli vs terenkripsi
        """
        if not user_id:
            return
        
        user = self.db.read_user_by_id(user_id, show_encrypted=True)
        if user:
            print("\n" + "="*70)
            print("🔐 PERBANDINGAN DATA ASLI VS TERENKRIPSI")
            print("="*70)
            print(f"\n{'Field':<15} {'Original':<30} {'Encrypted':<50}")
            print("-" * 95)
            print(f"{'Nama':<15} {user['nama']:<30} {user['nama_encrypted'][:50]}")
            print(f"{'Email':<15} {user['email']:<30} {user['email_encrypted'][:50]}")
            print(f"{'No. Telepon':<15} {user['no_telepon']:<30} {user['no_telepon_encrypted'][:50]}")
    
    def run(self):
        """
        Menjalankan aplikasi utama
        """
        # Koneksi ke database
        self.print_header()
        print("\n🔌 Menghubungkan ke database...")
        
        if not self.db.connect():
            print("\n❌ Gagal terhubung ke database!")
            print("💡 Pastikan MySQL sudah berjalan dan konfigurasi di config.py sudah benar")
            return
        
        # Buat tabel jika belum ada
        self.db.create_table()
        
        # Loop menu utama
        while self.running:
            self.print_menu()
            
            try:
                choice = input("Pilih menu (0-7): ").strip()
                
                if choice == '1':
                    self.create_user_menu()
                elif choice == '2':
                    self.read_all_users_menu()
                elif choice == '3':
                    self.read_user_by_id_menu()
                elif choice == '4':
                    self.update_user_menu()
                elif choice == '5':
                    self.delete_user_menu()
                elif choice == '6':
                    self.statistics_menu()
                elif choice == '7':
                    self.demo_encryption_menu()
                elif choice == '0':
                    print("\n👋 Terima kasih telah menggunakan aplikasi ini!")
                    self.running = False
                else:
                    print("\n❌ Pilihan tidak valid! Silakan pilih 0-7")
                
                if self.running and choice != '0':
                    input("\n⏎ Tekan Enter untuk kembali ke menu...")
                
            except KeyboardInterrupt:
                print("\n\n👋 Aplikasi dihentikan oleh user")
                self.running = False
            except Exception as e:
                print(f"\n❌ Error: {e}")
                input("\n⏎ Tekan Enter untuk kembali ke menu...")
        
        # Tutup koneksi database
        self.db.disconnect()


if __name__ == "__main__":
    app = CRUDApp()
    app.run()
