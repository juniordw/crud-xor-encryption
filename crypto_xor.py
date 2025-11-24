"""
Module Kriptografi Stream XOR
==============================
Module ini mengimplementasikan algoritma enkripsi simetris menggunakan XOR Stream Cipher.

Konsep Stream XOR:
- XOR (Exclusive OR) adalah operasi logika yang menghasilkan 1 jika bit berbeda, 0 jika sama
- Stream cipher bekerja dengan meng-XOR setiap byte data dengan byte kunci
- Karena XOR bersifat reversible (A XOR B XOR B = A), algoritma yang sama digunakan untuk enkripsi dan dekripsi

Keamanan:
- Kunci harus memiliki panjang yang sama atau lebih panjang dari data
- Kunci tidak boleh digunakan berulang (one-time pad untuk keamanan maksimal)
- Dalam implementasi ini, kunci akan di-repeat jika lebih pendek dari data
"""

import hashlib
import base64


class XORCipher:
    """
    Kelas untuk melakukan enkripsi dan dekripsi menggunakan XOR Stream Cipher
    """
    
    def __init__(self, key: str):
        """
        Inisialisasi cipher dengan kunci
        
        Args:
            key (str): Kunci untuk enkripsi/dekripsi
        """
        # Menggunakan SHA-256 untuk membuat kunci memiliki panjang tetap (32 bytes)
        # Ini memastikan kunci memiliki entropy yang baik
        self.key = hashlib.sha256(key.encode()).digest()
    
    def _xor_bytes(self, data: bytes) -> bytes:
        """
        Melakukan operasi XOR antara data dan kunci
        
        Proses:
        1. Untuk setiap byte dalam data, ambil posisinya
        2. XOR byte tersebut dengan byte kunci pada posisi (index % panjang_kunci)
        3. Modulo (%) memastikan kunci di-repeat jika data lebih panjang dari kunci
        
        Args:
            data (bytes): Data yang akan di-XOR
            
        Returns:
            bytes: Hasil XOR
        """
        # List comprehension untuk XOR setiap byte
        # data[i] adalah byte data, self.key[i % len(self.key)] adalah byte kunci
        # Operator ^ adalah XOR dalam Python
        return bytes([data[i] ^ self.key[i % len(self.key)] for i in range(len(data))])
    
    def encrypt(self, plaintext: str) -> str:
        """
        Enkripsi plaintext menjadi ciphertext
        
        Proses:
        1. Konversi string ke bytes menggunakan UTF-8 encoding
        2. XOR bytes tersebut dengan kunci
        3. Encode hasil XOR ke Base64 agar aman disimpan sebagai string di database
        
        Args:
            plaintext (str): Teks asli yang akan dienkripsi
            
        Returns:
            str: Teks terenkripsi dalam format Base64
        """
        if not plaintext:
            return ""
        
        # Konversi string ke bytes
        plaintext_bytes = plaintext.encode('utf-8')
        
        # XOR dengan kunci
        encrypted_bytes = self._xor_bytes(plaintext_bytes)
        
        # Encode ke Base64 untuk kemudahan penyimpanan
        # Base64 mengubah binary data menjadi ASCII string
        encrypted_base64 = base64.b64encode(encrypted_bytes).decode('utf-8')
        
        return encrypted_base64
    
    def decrypt(self, ciphertext: str) -> str:
        """
        Dekripsi ciphertext menjadi plaintext
        
        Proses:
        1. Decode Base64 string menjadi bytes
        2. XOR bytes tersebut dengan kunci (sama seperti enkripsi karena XOR reversible)
        3. Konversi bytes hasil dekripsi kembali ke string UTF-8
        
        Args:
            ciphertext (str): Teks terenkripsi dalam format Base64
            
        Returns:
            str: Teks asli hasil dekripsi
        """
        if not ciphertext:
            return ""
        
        # Decode dari Base64
        encrypted_bytes = base64.b64decode(ciphertext.encode('utf-8'))
        
        # XOR dengan kunci (operasi yang sama dengan enkripsi)
        decrypted_bytes = self._xor_bytes(encrypted_bytes)
        
        # Konversi bytes kembali ke string
        plaintext = decrypted_bytes.decode('utf-8')
        
        return plaintext


# Contoh penggunaan (untuk testing)
if __name__ == "__main__":
    # Inisialisasi cipher dengan kunci
    cipher = XORCipher("kunci_rahasia_123")
    
    # Data yang akan dienkripsi
    original_text = "Ini adalah data rahasia yang akan dienkripsi"
    print(f"Original Text: {original_text}")
    
    # Enkripsi
    encrypted = cipher.encrypt(original_text)
    print(f"Encrypted: {encrypted}")
    
    # Dekripsi
    decrypted = cipher.decrypt(encrypted)
    print(f"Decrypted: {decrypted}")
    
    # Verifikasi
    print(f"\nVerifikasi: {original_text == decrypted}")
