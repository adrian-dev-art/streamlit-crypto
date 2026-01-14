import struct
import json
import base64

MAGIC = b"KRIPTO"

def _20221310101_pack_secure_file(sender_id, receiver_id, encrypted_metadata, encrypted_file_data):
    """
    Packs data into a custom binary format.
    Structure:
    - MAGIC (6 bytes)
    - SENDER_ID_LEN (1 byte)
    - SENDER_ID (string)
    - RECEIVER_ID_LEN (1 byte)
    - RECEIVER_ID (string)
    - METADATA_LEN (4 bytes)
    - ENCRYPTED_METADATA (bytes)
    - ENCRYPTED_FILE_DATA (remaining bytes)
    """
    sender_bytes = sender_id.encode('utf-8')
    receiver_bytes = receiver_id.encode('utf-8')

    header = MAGIC
    header += struct.pack("B", len(sender_bytes))
    header += sender_bytes
    header += struct.pack("B", len(receiver_bytes))
    header += receiver_bytes
    header += struct.pack(">I", len(encrypted_metadata))

    return header + encrypted_metadata + encrypted_file_data

def _20221310101_unpack_secure_file(data):
    """Unpacks the custom binary format."""
    if not data.startswith(MAGIC):
        return None

    offset = len(MAGIC)

    sender_len = struct.unpack("B", data[offset:offset+1])[0]
    offset += 1
    sender_id = data[offset:offset+sender_len].decode('utf-8')
    offset += sender_len

    receiver_len = struct.unpack("B", data[offset:offset+1])[0]
    offset += 1
    receiver_id = data[offset:offset+receiver_len].decode('utf-8')
    offset += receiver_len

    meta_len = struct.unpack(">I", data[offset:offset+4])[0]
    offset += 4
    encrypted_metadata = data[offset:offset+meta_len]
    offset += meta_len

    encrypted_file_data = data[offset:]

    return {
        "sender_id": sender_id,
        "receiver_id": receiver_id,
        "encrypted_metadata": encrypted_metadata,
        "encrypted_file_data": encrypted_file_data
    }
