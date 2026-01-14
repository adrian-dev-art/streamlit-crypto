# KriptoDoc: Digital Document Verification System
**UAS Kriptografi - NIM: 20221310101**

## 1. Pendahuluan
KriptoDoc adalah sistem verifikasi dokumen digital berbasis Python dan Streamlit. Sistem ini dirancang untuk memberikan keamanan tingkat tinggi dalam pengiriman dokumen DOCX melalui teknik tanda tangan digital dan enkripsi hibrida.

## 2. Fitur Utama
- **Manajemen Kunci RSA**: Pembuatan pasangan kunci publik dan privat 2048-bit untuk setiap pengguna.
- **Tanda Tangan Digital**: Menggunakan SHA-256 untuk hashing dan RSA untuk penandatanganan.
- **Enkripsi Hibrida**: Menggabungkan kecepatan AES-256 dengan keamanan RSA-2048 untuk mengenkripsi seluruh file dokumen.
- **Integrasi QR Code**: Menyimpan metadata terenkripsi (tanda tangan) ke dalam QR Code yang terlihat di dokumen.
- **Steganografi Dokumen**: Menyembunyikan data file terenkripsi di dalam file DOCX sebagai teks tersembunyi.

## 3. Alur Kerja Sistem (Flow)

### A. Sisi Pengirim (Sender)
1. **Input**: Pengirim memilih penerima dan mengunggah file `.docx`.
2. **Hashing**: Sistem mengekstrak teks dari dokumen dan membuat hash SHA-256.
3. **Signing**: Hash tersebut ditandatangani menggunakan kunci privat pengirim (`nim20221310101_sign_hash`).
4. **Encryption**:
   - Seluruh byte file dokumen dienkripsi menggunakan kunci AES acak.
   - Kunci AES dienkripsi menggunakan kunci publik penerima (`nim20221310101_encrypt_with_public_key`).
5. **Packaging**:
   - QR Code dibuat berisi tanda tangan terenkripsi.
   - File dokumen baru dibuat dengan QR Code di halaman pertama.
   - Data file terenkripsi disisipkan sebagai teks tersembunyi di akhir dokumen.

### B. Sisi Penerima (Receiver)
1. **Input**: Penerima mengunggah file secure `.docx`.
2. **Extraction**: Sistem mengekstrak data dari QR Code dan mengambil data tersembunyi dari dokumen.
3. **Decryption**:
   - Penerima menggunakan kunci privatnya untuk mendekripsi kunci AES.
   - Kunci AES digunakan untuk mengembalikan file `.docx` asli.
4. **Verification**:
   - Sistem mengambil teks dari file yang telah didekripsi.
   - Hash baru dibuat dari teks tersebut.
   - Tanda tangan diverifikasi menggunakan kunci publik pengirim (`nim20221310101_verify_signature`).
5. **Output**: Jika valid, dokumen asli dapat diunduh dan kontennya ditampilkan.

## 4. Struktur Kode
- `app.py`: Antarmuka Streamlit dan logika aplikasi utama.
- `crypto_utils.py`: Fungsi kriptografi (RSA, AES, SHA-256).
- `docx_utils.py`: Manipulasi file DOCX dan pengolahan QR Code.
- `users.json`: Database sederhana untuk menyimpan kunci pengguna.

## 5. Keamanan
- **Integritas**: Dijamin oleh hash SHA-256.
- **Otentikasi**: Dijamin oleh tanda tangan digital RSA.
- **Kerahasiaan**: Dijamin oleh enkripsi hibrida RSA + AES.
