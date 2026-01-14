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
    # RSA 2048 with OAEP SHA256 always results in 256 bytes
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
