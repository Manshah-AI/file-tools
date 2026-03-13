import binascii
import os

FILE_SIGNATURES = {
    "89504E47": "PNG Image",
    "25504446": "PDF Document",
    "504B0304": "ZIP Archive",
    "FFD8FF": "JPEG Image",
}

def detect_file_type(filepath):

    # extension check
    ext = os.path.splitext(filepath)[1]
    print("File extension:", ext)

    with open(filepath, "rb") as f:
        header = f.read(8)

    hex_header = binascii.hexlify(header).decode().upper()

    for sig in FILE_SIGNATURES:
        if hex_header.startswith(sig):
            return FILE_SIGNATURES[sig]

    return "Unknown File Type"