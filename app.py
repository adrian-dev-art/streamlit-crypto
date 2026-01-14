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
