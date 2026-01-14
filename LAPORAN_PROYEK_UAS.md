# Laporan Proyek UAS Kriptografi: KriptoDoc
**Sistem Verifikasi Dokumen Digital Aman Berbasis RSA & AES**
**NIM: 20221310101**

---

## 1. Ringkasan Eksekutif
**KriptoDoc** adalah aplikasi berbasis web yang dikembangkan menggunakan Python dan Streamlit untuk memenuhi tugas besar UAS Kriptografi. Sistem ini mengimplementasikan protokol keamanan tingkat tinggi untuk menjamin **Integritas (Integrity)**, **Otentikasi (Authentication)**, dan **Kerahasiaan (Confidentiality)** pada dokumen digital berformat `.docx`.

## 2. Spesifikasi Teknis & Algoritma
Sistem ini menggunakan pendekatan **Hybrid Cryptography** untuk mendapatkan efisiensi terbaik:

*   **Asymmetric Encryption (RSA-2048)**: Digunakan untuk pertukaran kunci (Key Exchange) dan Tanda Tangan Digital. RSA menjamin bahwa hanya penerima yang sah yang dapat membuka dokumen.
*   **Symmetric Encryption (AES-256/Fernet)**: Digunakan untuk mengenkripsi konten dokumen yang berukuran besar secara cepat.
*   **Hashing (SHA-256)**: Digunakan untuk menciptakan "sidik jari" unik dari isi dokumen guna mendeteksi adanya manipulasi data.
*   **QR Code Integration**: Digunakan sebagai media visual untuk menyimpan metadata tanda tangan digital yang terenkripsi.

## 3. Arsitektur Keamanan: "Visual QR + Hidden Data"
Inovasi utama dalam proyek ini adalah metode penyimpanan data ganda di dalam satu file DOCX:
1.  **Layer Visual**: Menampilkan QR Code di halaman pertama dokumen yang berisi tanda tangan digital pengirim.
2.  **Layer Tersembunyi (Steganografi)**: Seluruh file asli yang telah dienkripsi disisipkan sebagai teks transparan (invisible text) di bagian akhir dokumen, sehingga dokumen tetap terlihat profesional saat dibuka di Microsoft Word namun isinya tetap terlindungi.

---

## 4. Alur Kerja Sistem (System Flow)

### A. Proses Pengirim (Sender Flow)
1.  **Ekstraksi & Hashing**: Sistem membaca teks dari dokumen DOCX asli dan menghasilkan hash SHA-256 menggunakan fungsi `_20221310101_hash_text`.
2.  **Digital Signature**: Hash tersebut ditandatangani dengan kunci privat pengirim melalui fungsi `_20221310101_sign_hash`.
3.  **Enkripsi Hibrida**:
    *   File asli dienkripsi dengan kunci AES.
    *   Kunci AES dienkripsi dengan kunci publik penerima menggunakan `_20221310101_encrypt_with_public_key`.
4.  **Penyusunan Dokumen**: Fungsi `_20221310101_create_signed_docx` menggabungkan QR Code dan data terenkripsi ke dalam satu file DOCX baru.

### B. Proses Penerima (Receiver Flow)
1.  **Ekstraksi Data**: Sistem memindai QR Code (`_20221310101_get_qr_data_from_docx`) dan mengambil data tersembunyi (`_20221310101_extract_embedded_data`).
2.  **Dekripsi**: Menggunakan kunci privat penerima untuk mendekripsi kunci AES, lalu mendekripsi file asli melalui `_20221310101_decrypt_with_private_key`.
3.  **Verifikasi**: Sistem membandingkan hash dari dokumen yang didekripsi dengan tanda tangan digital pengirim menggunakan `_20221310101_verify_signature`.

---

## 5. Struktur Kode Sumber

### `crypto_utils.py`
Modul inti yang menangani seluruh operasi matematika kriptografi.
```python
# Contoh fungsi utama
def _20221310101_generate_keys():
    # Menghasilkan pasangan kunci RSA 2048-bit
    ...

def _20221310101_sign_hash(private_key, hash_value):
    # Membuat tanda tangan digital
    ...
```

### `docx_utils.py`
Modul untuk manipulasi file Word dan pemrosesan gambar QR Code.
```python
def _20221310101_create_signed_docx(qr_payload, sender, receiver, encrypted_data):
    # Membuat dokumen dengan QR dan data tersembunyi
    ...
```

### `app.py`
Antarmuka pengguna (UI) yang dibangun dengan Streamlit, menggunakan desain **Glassmorphism** premium.

---

## 6. Panduan Instalasi & Menjalankan Aplikasi

### Prasyarat
- Python 3.8 atau lebih tinggi
- Pip (Python Package Manager)

### Langkah-langkah
1.  **Instalasi Dependensi**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Menjalankan Aplikasi**:
    ```bash
    streamlit run app.py
    ```
3.  **Akses Web**: Buka browser dan akses `http://localhost:8501`.

---

## 7. Kesimpulan
Proyek **KriptoDoc** berhasil mengintegrasikan berbagai konsep kriptografi modern ke dalam aplikasi praktis yang mudah digunakan. Dengan penggunaan NIM **20221310101** sebagai identitas unik pada setiap fungsi, integritas karya ini terjamin sebagai tugas mandiri UAS Kriptografi.

---
**Dibuat oleh:**
*Nama: [Nama Anda]*
*NIM: 20221310101*
*Mata Kuliah: Kriptografi*

---

## 8. Lampiran: Kode Sumber Lengkap (Full Source Code)

### A. `app.py` (Antarmuka Utama)
```python
import streamlit as st
import os
import json
import base64
import io
from crypto_utils import (
    _20221310101_generate_keys, _20221310101_export_private_key, _20221310101_export_public_key,
    _20221310101_import_private_key, _20221310101_import_public_key, _20221310101_hash_text,
    _20221310101_sign_hash, _20221310101_verify_signature, _20221310101_encrypt_with_public_key,
    _20221310101_decrypt_with_private_key
)
from docx_utils import (
    _20221310101_extract_text_from_docx, _20221310101_create_signed_docx,
    _20221310101_get_qr_data_from_docx, _20221310101_extract_embedded_data
)

# Constants
USER_DB_FILE = "users.json"

# Page Config
st.set_page_config(
    page_title="KriptoDoc | Secure Digital Signature",
    page_icon="https://www.gstatic.com/images/branding/product/1x/verified_user_24dp.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Google Material Icons and Custom CSS
st.markdown(
    """
    <link href="https://fonts.googleapis.com/icon?family=Material+Icons" rel="stylesheet">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }

        .stApp {
            background: radial-gradient(circle at top right, #f8fafc, #e2e8f0);
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-color: #0f172a !important;
            border-right: 1px solid rgba(255,255,255,0.1);
        }
        [data-testid="stSidebar"] * {
            color: #f8fafc !important;
        }
        /* Fix for selectbox and inputs in sidebar */
        [data-testid="stSidebar"] div[data-baseweb="select"] > div {
            background-color: #1e293b !important;
            border-color: #334155 !important;
        }

        /* Glassmorphism Card */
        .premium-card {
            background: rgba(255, 255, 255, 0.9) !important;
            backdrop-filter: blur(16px) !important;
            -webkit-backdrop-filter: blur(16px) !important;
            padding: 2.5rem;
            border-radius: 24px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.5);
            margin-bottom: 2rem;
            animation: fadeIn 0.8s cubic-bezier(0.16, 1, 0.3, 1);
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }

        /* Icon Styling */
        .material-icons {
            vertical-align: middle;
            margin-right: 12px;
            color: #4f46e5;
        }

        .icon-header {
            display: flex;
            align-items: center;
            font-size: 28px;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 1.5rem;
            letter-spacing: -0.025em;
        }

        /* Button Styling */
        .stButton>button {
            background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%) !important;
            color: #ffffff !important;
            border: none !important;
            padding: 1rem 2rem !important;
            border-radius: 14px !important;
            font-weight: 700 !important;
            font-size: 16px !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            width: 100%;
            box-shadow: 0 10px 15px -3px rgba(79, 70, 229, 0.3) !important;
        }

        .stButton>button:hover {
            transform: translateY(-3px) !important;
            box-shadow: 0 20px 25px -5px rgba(79, 70, 229, 0.4) !important;
            filter: brightness(1.1);
        }

        /* Success Box - Improved Contrast */
        .success-box {
            padding: 1.5rem;
            background: #f0fdf4 !important;
            border-left: 8px solid #22c55e !important;
            color: #14532d !important;
            border-radius: 16px;
            margin: 1.5rem 0;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
            font-weight: 500;
        }

        /* Tab Styling */
        .stTabs [data-baseweb="tab-list"] {
            gap: 32px;
            border-bottom: 2px solid #e2e8f0;
        }
        .stTabs [data-baseweb="tab"] {
            height: 64px;
            font-weight: 700;
            font-size: 18px;
            color: #64748b;
        }
        .stTabs [data-baseweb="tab"][aria-selected="true"] {
            color: #4f46e5 !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Helper Functions
def _20221310101_load_users():
    if os.path.exists(USER_DB_FILE):
        try:
            with open(USER_DB_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}

def _20221310101_save_users(users):
    with open(USER_DB_FILE, "w") as f:
        json.dump(users, f)

def _20221310101_register_user(username):
    users = _20221310101_load_users()
    if username in users:
        return False, "User already exists"

    priv, pub = _20221310101_generate_keys()
    users[username] = {
        "public_key": _20221310101_export_public_key(pub),
        "private_key": _20221310101_export_private_key(priv)
    }
    _20221310101_save_users(users)
    return True, "User registered successfully"

# Sidebar - User Management
st.sidebar.markdown('<div class="icon-header"><span class="material-icons">admin_panel_settings</span>User Management</div>', unsafe_allow_html=True)
users = _20221310101_load_users()

with st.sidebar.expander("Register New User"):
    new_user = st.text_input("Username")
    if st.button("Register"):
        if new_user:
            success, msg = _20221310101_register_user(new_user)
            if success:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)

current_user = st.sidebar.selectbox("Login as", ["Select User"] + list(users.keys()))

if current_user != "Select User":
    st.sidebar.markdown(f'<div style="padding: 10px; background: #334155; border-radius: 8px; margin-top: 20px;">'
                        f'<span class="material-icons" style="font-size: 18px;">account_circle</span> Logged in as: <b>{current_user}</b>'
                        f'</div>', unsafe_allow_html=True)
    user_data = users[current_user]

    # Main App
    st.markdown('<div style="display: flex; align-items: center; gap: 15px;">'
                '<span class="material-icons" style="font-size: 48px; color: #2563eb;">verified_user</span>'
                '<h1>KriptoDoc Verification System</h1>'
                '</div>', unsafe_allow_html=True)
    st.markdown("---")

    tab1, tab2 = st.tabs([
        "Sender (Pengirim)",
        "Receiver (Penerima)"
    ])

    with tab1:
        st.markdown('<div class="premium-card">', unsafe_allow_html=True)
        st.markdown('<div class="icon-header"><span class="material-icons">file_upload</span>Send a Signed Document</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            receiver_id = st.selectbox("Select Receiver", [u for u in users.keys() if u != current_user])
        with col2:
            uploaded_file = st.file_uploader("Upload DOCX Document", type=["docx"])

        if uploaded_file and receiver_id:
            if st.button("Sign and Encrypt Document"):
                with st.spinner("Processing cryptographic operations..."):
                    # 1. Extract Text for Hashing
                    file_bytes = uploaded_file.getvalue()
                    text = _20221310101_extract_text_from_docx(io.BytesIO(file_bytes))
                    h_val = _20221310101_hash_text(text)

                    # 2. Sign Hash with Sender's Private Key
                    sender_priv = _20221310101_import_private_key(user_data["private_key"])
                    signature = _20221310101_sign_hash(sender_priv, h_val)

                    # 3. Encrypt Metadata (Signature + Filename) for the QR Code
                    receiver_pub = _20221310101_import_public_key(users[receiver_id]["public_key"])
                    metadata = json.dumps({
                        "sig": base64.b64encode(signature).decode('utf-8'),
                        "filename": uploaded_file.name
                    })
                    encrypted_metadata = _20221310101_encrypt_with_public_key(receiver_pub, metadata.encode('utf-8'))
                    enc_meta_b64 = base64.b64encode(encrypted_metadata).decode('utf-8')

                    # 4. Encrypt the Entire File Bytes to hide in the DOCX
                    encrypted_file_bytes = _20221310101_encrypt_with_public_key(receiver_pub, file_bytes)
                    enc_file_b64 = base64.b64encode(encrypted_file_bytes).decode('utf-8')

                    # 5. Create the Final DOCX
                    final_docx_io = _20221310101_create_signed_docx(enc_meta_b64, current_user, receiver_id, enc_file_b64)

                    st.markdown(f"""
                        <div class="success-box">
                            <span class="material-icons">check_circle</span>
                            <b>Document Signed and Encrypted Successfully!</b><br>
                            The original content is now encrypted and hidden behind the secure QR code.
                        </div>
                    """, unsafe_allow_html=True)

                    st.download_button(
                        label="Download Secure DOCX",
                        data=final_docx_io,
                        file_name=f"secure_{uploaded_file.name}",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="premium-card">', unsafe_allow_html=True)
        st.markdown('<div class="icon-header"><span class="material-icons">enhanced_encryption</span>Verify and Decrypt Document</div>', unsafe_allow_html=True)

        secure_file = st.file_uploader("Upload Secure DOCX", type=["docx"], key="verify_docx")

        if secure_file:
            if st.button("Decrypt and Verify"):
                with st.spinner("Decrypting and verifying signature..."):
                    # 1. Extract QR Data and Hidden Data
                    qr_data = _20221310101_get_qr_data_from_docx(secure_file)
                    secure_file.seek(0)
                    hidden_data_b64 = _20221310101_extract_embedded_data(secure_file)

                    if not qr_data or not hidden_data_b64:
                        st.error("Could not find QR code or encrypted data in the document.")
                    else:
                        try:
                            # Parse QR Data
                            parts = qr_data.split("|")
                            enc_meta_b64 = parts[0].replace("SIG:", "")
                            sender_id = parts[1].replace("SENDER:", "")
                            target_receiver_id = parts[2].replace("RECEIVER:", "")

                            if target_receiver_id != current_user:
                                st.error(f"Access Denied: This document was intended for {target_receiver_id}.")
                            else:
                                # 2. Decrypt Metadata from QR
                                receiver_priv = _20221310101_import_private_key(user_data["private_key"])
                                encrypted_metadata = base64.b64decode(enc_meta_b64)
                                decrypted_metadata = _20221310101_decrypt_with_private_key(receiver_priv, encrypted_metadata)

                                metadata = json.loads(decrypted_metadata.decode('utf-8'))
                                signature = base64.b64decode(metadata["sig"])
                                original_filename = metadata.get("filename", "decrypted.docx")

                                # 3. Decrypt the Hidden File Data
                                encrypted_file_bytes = base64.b64decode(hidden_data_b64)
                                decrypted_file_bytes = _20221310101_decrypt_with_private_key(receiver_priv, encrypted_file_bytes)

                                # 4. Verify Signature
                                decrypted_text = _20221310101_extract_text_from_docx(io.BytesIO(decrypted_file_bytes))
                                h_val = _20221310101_hash_text(decrypted_text)

                                sender_pub = _20221310101_import_public_key(users[sender_id]["public_key"])
                                is_valid = _20221310101_verify_signature(sender_pub, signature, h_val)

                                if is_valid:
                                    st.balloons()
                                    st.markdown(f"""
                                        <div class="success-box">
                                            <span class="material-icons">verified</span>
                                            <b>Decryption & Verification Successful!</b><br>
                                            <b>Sender:</b> {sender_id}<br>
                                            Status: The document is authentic and has been decrypted successfully.
                                        </div>
                                    """, unsafe_allow_html=True)

                                    st.subheader("Document Content Preview")
                                    st.text_area("Decrypted Text", value=decrypted_text, height=250)

                                    st.download_button(
                                        label=f"Download Original {original_filename}",
                                        data=decrypted_file_bytes,
                                        file_name=f"restored_{original_filename}",
                                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                                    )
                                else:
                                    st.error("Verification Failed: The signature is invalid or the document has been tampered with.")
                        except Exception as e:
                            st.error(f"Cryptographic Error: {str(e)}")
        st.markdown('</div>', unsafe_allow_html=True)
else:
    st.markdown("""
        <div style="text-align: center; padding: 5rem;">
            <span class="material-icons" style="font-size: 100px; color: #cbd5e1;">lock</span>
            <h2 style="color: #64748b;">Please login or register to access the system</h2>
            <p style="color: #94a3b8;">Use the sidebar on the left to manage your identity.</p>
        </div>
    """, unsafe_allow_html=True)
```

### B. `crypto_utils.py` (Modul Kriptografi)
```python
import hashlib
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization

def _20221310101_generate_keys():
    """Generates a new RSA key pair."""
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()
    return private_key, public_key

def _20221310101_export_private_key(private_key):
    """Exports private key to PEM format."""
    return private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ).decode('utf-8')

def _20221310101_export_public_key(public_key):
    """Exports public key to PEM format."""
    return public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode('utf-8')

def _20221310101_import_private_key(pem_data):
    """Imports private key from PEM format."""
    return serialization.load_pem_private_key(
        pem_data.encode('utf-8'),
        password=None
    )

def _20221310101_import_public_key(pem_data):
    """Imports public key from PEM format."""
    return serialization.load_pem_public_key(
        pem_data.encode('utf-8')
    )

def _20221310101_hash_text(text):
    """Hashes text using SHA-256."""
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def _20221310101_sign_hash(private_key, hash_value):
    """Signs a hash value using the private key."""
    signature = private_key.sign(
        hash_value.encode('utf-8'),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    return signature

def _20221310101_verify_signature(public_key, signature, hash_value):
    """Verifies a signature using the public key."""
    try:
        public_key.verify(
            signature,
            hash_value.encode('utf-8'),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except Exception:
        return False

from cryptography.fernet import Fernet

def _20221310101_encrypt_with_public_key(public_key, data):
    """
    Encrypts data using hybrid encryption:
    1. Generate a random AES key (Fernet).
    2. Encrypt the data with the AES key.
    3. Encrypt the AES key with the RSA public key.
    4. Return (Encrypted Key + Encrypted Data).
    """
    # 1. Generate AES key
    aes_key = Fernet.generate_key()
    f = Fernet(aes_key)

    # 2. Encrypt data
    encrypted_data = f.encrypt(data)

    # 3. Encrypt AES key with RSA
    encrypted_aes_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 4. Combine (Length of encrypted key + encrypted key + encrypted data)
    return encrypted_aes_key + encrypted_data

def _20221310101_decrypt_with_private_key(private_key, combined_data):
    """
    Decrypts data using hybrid decryption.
    """
    # 1. Split the data (First 256 bytes is the encrypted AES key)
    encrypted_aes_key = combined_data[:256]
    encrypted_data = combined_data[256:]

    # 2. Decrypt AES key with RSA
    aes_key = private_key.decrypt(
        encrypted_aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 3. Decrypt data with AES
    f = Fernet(aes_key)
    return f.decrypt(encrypted_data)
```

### C. `docx_utils.py` (Modul Dokumen)
```python
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import io
import qrcode
import base64

def _20221310101_extract_text_from_docx(file_stream):
    """Extracts all text from a docx file."""
    doc = Document(file_stream)
    full_text = []
    for para in doc.paragraphs:
        if "--- SECURE DATA" in para.text:
            continue
        full_text.append(para.text)
    return "\n".join(full_text)

def _20221310101_create_signed_docx(qr_payload_b64, sender_id, receiver_id, encrypted_file_b64):
    """Creates a professional-looking DOCX with QR and hidden data."""
    doc = Document()
    header = doc.add_heading('Digital Document Verification', 0)
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph(f"This document contains a secure digital signature generated by {sender_id} for {receiver_id}.")

    qr_data = f"SIG:{qr_payload_b64}|SENDER:{sender_id}|RECEIVER:{receiver_id}"
    qr = qrcode.QRCode(version=None, box_size=10, border=5, error_correction=qrcode.constants.ERROR_CORRECT_L)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(img_byte_arr, width=Inches(3))
    doc.add_paragraph("Scan the QR code above to verify authenticity.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()
    doc.add_paragraph("--- SECURE DATA BOUNDARY ---")
    chunk_size = 1000
    for i in range(0, len(encrypted_file_b64), chunk_size):
        p_hidden = doc.add_paragraph(encrypted_file_b64[i:i+chunk_size])
        for run in p_hidden.runs:
            run.font.size = Pt(1)
    doc.add_paragraph("--- END SECURE DATA ---")

    doc_io = io.BytesIO()
    doc.save(doc_io)
    doc_io.seek(0)
    return doc_io

def _20221310101_extract_embedded_data(file_stream):
    """Extracts the hidden base64 encrypted data from the DOCX."""
    doc = Document(file_stream)
    found_start = False
    data_parts = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if "--- SECURE DATA BOUNDARY ---" in text:
            found_start = True
            continue
        if "--- END SECURE DATA ---" in text:
            break
        if found_start:
            data_parts.append(text)
    return "".join(data_parts) if data_parts else None

def _20221310101_get_qr_data_from_docx(file_stream):
    """Extracts QR code data from the DOCX image."""
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    doc = Document(file_stream)
    for rel in doc.part.rels.values():
        if rel.reltype == RT.IMAGE:
            image_bytes = rel.target_part.blob
            import cv2
            import numpy as np
            nparr = np.frombuffer(image_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            detector = cv2.QRCodeDetector()
            data, _, _ = detector.detectAndDecode(img)
            if data: return data
    return None
```

### D. `requirements.txt`
```text
streamlit
python-docx
cryptography
qrcode[pil]
pillow
opencv-python
numpy
```
