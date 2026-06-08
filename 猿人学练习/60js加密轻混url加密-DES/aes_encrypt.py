"""AES-ECB encrypt / decrypt — now delegates to shared.crypto_utils."""

import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.crypto_utils import aes_ecb_encrypt, aes_ecb_decrypt  # noqa: E402


def encrypt(key, text):
    return aes_ecb_encrypt(key, text)


def decrypt(key, text):
    return aes_ecb_decrypt(key, text)
