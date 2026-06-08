"""Shared cryptographic helpers.

Consolidates duplicated MD5 / Base64 / AES-ECB / AES-CBC / RC4 routines.
"""

import base64
import hashlib


# ---------------------------------------------------------------------------
# MD5
# ---------------------------------------------------------------------------

def md5_hex(text, encoding="utf-8"):
    """Return the 32-char lowercase hex MD5 digest of *text*."""
    return hashlib.md5(text.encode(encoding)).hexdigest().lower()


def md5_hex_16(text, encoding="utf-8"):
    """Return the 16-char (middle) hex MD5 digest of *text*."""
    return md5_hex(text, encoding)[8:-8]


# ---------------------------------------------------------------------------
# Base64
# ---------------------------------------------------------------------------

def base64_encode(text, encoding="utf-8"):
    """Base64-encode a string and return the result as ``str``."""
    return base64.b64encode(text.encode(encoding)).decode("utf-8")


def base64_decode(text, encoding="utf-8"):
    """Base64-decode a string and return raw ``bytes``."""
    return base64.b64decode(text.encode(encoding) if isinstance(text, str) else text)


# ---------------------------------------------------------------------------
# PKCS helpers
# ---------------------------------------------------------------------------

def pkcs7_pad(data, block_size=16):
    """PKCS#7-pad *data* (bytes) to *block_size*."""
    if isinstance(data, str):
        data = data.encode("utf-8")
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)


def _zero_pad(value, block_size=16):
    """Pad *value* with null bytes to a multiple of *block_size* (legacy compat)."""
    if isinstance(value, str):
        value = value.encode("utf-8")
    while len(value) % block_size != 0:
        value += b"\0"
    return value


# ---------------------------------------------------------------------------
# AES
# ---------------------------------------------------------------------------

def aes_ecb_encrypt(key, plaintext):
    """AES-ECB encrypt *plaintext* with *key*, return Base64 ``str``.

    Uses zero-padding for backward compatibility with existing scripts.
    """
    from Crypto.Cipher import AES

    cipher = AES.new(_zero_pad(key), AES.MODE_ECB)
    ct = cipher.encrypt(_zero_pad(plaintext))
    return base64.encodebytes(ct).decode("utf-8")


def aes_ecb_decrypt(key, ciphertext_b64):
    """AES-ECB decrypt a Base64-encoded *ciphertext_b64* with *key*.

    Returns the plaintext ``str`` (null-padding stripped).
    """
    from Crypto.Cipher import AES

    cipher = AES.new(_zero_pad(key), AES.MODE_ECB)
    raw = base64.decodebytes(ciphertext_b64.encode("utf-8"))
    return cipher.decrypt(raw).decode("utf-8").rstrip("\0")


def aes_cbc_encrypt(key, plaintext, iv):
    """AES-CBC encrypt *plaintext* with *key* and *iv*, return Base64 ``bytes``."""
    from Crypto.Cipher import AES

    if isinstance(key, str):
        key = key.encode("utf-8")
    if isinstance(iv, str):
        iv = iv.encode("utf-8")
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return base64.b64encode(cipher.encrypt(pkcs7_pad(plaintext)))


def aes_cbc_decrypt(key, ciphertext_b64, iv):
    """AES-CBC decrypt Base64-encoded *ciphertext_b64* with *key* and *iv*."""
    from Crypto.Cipher import AES

    if isinstance(key, str):
        key = key.encode("utf-8")
    if isinstance(iv, str):
        iv = iv.encode("utf-8")
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.decrypt(base64.b64decode(ciphertext_b64))


# ---------------------------------------------------------------------------
# RC4 (ARC4)
# ---------------------------------------------------------------------------

def rc4_encrypt(data, key):
    """RC4-encrypt *data* with *key*, return Base64 ``str``."""
    from Crypto.Cipher import ARC4

    cipher = ARC4.new(key.encode("utf-8") if isinstance(key, str) else key)
    ct = cipher.encrypt(data.encode("utf-8") if isinstance(data, str) else data)
    return base64.b64encode(ct).decode("utf-8")


def rc4_decrypt(data_b64, key, result_encoding="gbk"):
    """RC4-decrypt Base64-encoded *data_b64* with *key*, return ``str``."""
    from Crypto.Cipher import ARC4

    raw = base64.b64decode(data_b64)
    cipher = ARC4.new(key.encode("utf-8") if isinstance(key, str) else key)
    return cipher.decrypt(raw).decode(result_encoding)
