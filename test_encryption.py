"""
Script Testing untuk XOR Cipher
================================
Script ini digunakan untuk menguji apakah implementasi XOR cipher
bekerja dengan benar sebelum menjalankan aplikasi utama.

Dibuat: 2025

Cara menjalankan:
    python test_encryption.py
"""

from crypto_xor import XORCipher


def test_basic_encryption():
    """
    Test dasar enkripsi dan dekripsi
    """
    print("="*70)
    print("TEST 1: Enkripsi dan Dekripsi Dasar")
    print("="*70)
    
    cipher = XORCipher("TestKey123")
    
    # Test cases
    test_cases = [
        "Hello World",
        "Indonesia Merdeka!",
        "12345678990",
        "email@example.com",
        "Jalan Sudirman No. 123, Jakarta Selatan"
    ]
    
    all_passed = True
    
    for i, original in enumerate(test_cases, 1):
        encrypted = cipher.encrypt(original)
        decrypted = cipher.decrypt(encrypted)
        
        passed = original == decrypted
        status = "✅ PASS" if passed else "❌ FAIL"
        
        print(f"\nTest Case {i}: {status}")
        print(f"  Original : {original}")
        print(f"  Encrypted: {encrypted[:50]}{'...' if len(encrypted) > 50 else ''}")
        print(f"  Decrypted: {decrypted}")
        
        if not passed:
            all_passed = False
    
    print("\n" + "="*70)
    if all_passed:
        print("✅ Semua test BERHASIL!")
    else:
        print("❌ Ada test yang GAGAL!")
    print("="*70)
    
    return all_passed


def test_different_keys():
    """
    Test dengan kunci yang berbeda menghasilkan enkripsi berbeda
    """
    print("\n" + "="*70)
    print("TEST 2: Kunci Berbeda Menghasilkan Enkripsi Berbeda")
    print("="*70)
    
    text = "Data Rahasia"
    
    cipher1 = XORCipher("Key1")
    cipher2 = XORCipher("Key2")
    
    encrypted1 = cipher1.encrypt(text)
    encrypted2 = cipher2.encrypt(text)
    
    print(f"\nTeks Original    : {text}")
    print(f"Enkripsi (Key1)  : {encrypted1}")
    print(f"Enkripsi (Key2)  : {encrypted2}")
    
    if encrypted1 != encrypted2:
        print("\n✅ PASS: Kunci berbeda menghasilkan enkripsi berbeda")
        return True
    else:
        print("\n❌ FAIL: Kunci berbeda menghasilkan enkripsi sama!")
        return False


def test_empty_string():
    """
    Test dengan string kosong
    """
    print("\n" + "="*70)
    print("TEST 3: String Kosong")
    print("="*70)
    
    cipher = XORCipher("AnyKey")
    
    encrypted = cipher.encrypt("")
    decrypted = cipher.decrypt("")
    
    print(f"\nString kosong dienkripsi: '{encrypted}'")
    print(f"String kosong didekripsi: '{decrypted}'")
    
    if encrypted == "" and decrypted == "":
        print("\n✅ PASS: String kosong handled dengan benar")
        return True
    else:
        print("\n❌ FAIL: String kosong tidak dihandle dengan benar")
        return False


def test_unicode_characters():
    """
    Test dengan karakter Unicode (bahasa Indonesia)
    """
    print("\n" + "="*70)
    print("TEST 4: Karakter Unicode (Bahasa Indonesia)")
    print("="*70)
    
    cipher = XORCipher("KunciRahasia")
    
    text = "Café, naïve, résumé, 日本語, العربية"
    encrypted = cipher.encrypt(text)
    decrypted = cipher.decrypt(encrypted)
    
    print(f"\nOriginal : {text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    
    if text == decrypted:
        print("\n✅ PASS: Karakter Unicode handled dengan benar")
        return True
    else:
        print("\n❌ FAIL: Karakter Unicode tidak dihandle dengan benar")
        return False


def test_long_text():
    """
    Test dengan teks panjang
    """
    print("\n" + "="*70)
    print("TEST 5: Teks Panjang")
    print("="*70)
    
    cipher = XORCipher("LongTextKey")
    
    # Teks panjang (lebih dari 500 karakter)
    text = """
    Lorem ipsum dolor sit amet, consectetur adipiscing elit. 
    Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. 
    Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris 
    nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in 
    reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla 
    pariatur. Excepteur sint occaecat cupidatat non proident, sunt in 
    culpa qui officia deserunt mollit anim id est laborum. 
    This is a long text to test the XOR cipher implementation.
    """ * 3  # Repeat 3x untuk make it longer
    
    encrypted = cipher.encrypt(text)
    decrypted = cipher.decrypt(encrypted)
    
    print(f"\nPanjang teks original: {len(text)} karakter")
    print(f"Panjang teks encrypted: {len(encrypted)} karakter")
    print(f"Teks original (preview): {text[:100]}...")
    print(f"Teks encrypted (preview): {encrypted[:100]}...")
    
    if text == decrypted:
        print("\n✅ PASS: Teks panjang handled dengan benar")
        return True
    else:
        print("\n❌ FAIL: Teks panjang tidak dihandle dengan benar")
        return False


def run_all_tests():
    """
    Jalankan semua test
    """
    print("\n" + "="*70)
    print("  MENJALANKAN SEMUA TEST UNTUK XOR CIPHER")
    print("="*70 + "\n")
    
    results = []
    
    # Jalankan semua test
    results.append(("Basic Encryption/Decryption", test_basic_encryption()))
    results.append(("Different Keys", test_different_keys()))
    results.append(("Empty String", test_empty_string()))
    results.append(("Unicode Characters", test_unicode_characters()))
    results.append(("Long Text", test_long_text()))
    
    # Summary
    print("\n" + "="*70)
    print("  TEST SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {test_name:<35} {status}")
    
    print("="*70)
    print(f"  Total: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    print("="*70)
    
    if passed == total:
        print("\n🎉 SEMUA TEST BERHASIL! XOR Cipher implementation bekerja dengan sempurna.")
    else:
        print(f"\n⚠️  {total - passed} test gagal. Silakan cek implementasi.")
    
    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    
    # Exit code (0 = success, 1 = failure)
    import sys
    sys.exit(0 if success else 1)
