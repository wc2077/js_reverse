"""RC4 encrypt / decrypt — now delegates to shared.crypto_utils."""

import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '..', '..'))

from shared.crypto_utils import rc4_encrypt, rc4_decrypt  # noqa: E402


def encrypt(data, key1):
    return rc4_encrypt(data, key1)


def decrypt(data, key1):
    return rc4_decrypt(data, key1)


if __name__ == "__main__":
    data = (
        'yVRgZ6DVKwYwaqb3CsPFrqsanQvDUS/6MqHLTaztbqc+8nVQ26ZIwrEYViYNyLc7I7WT'
        'IkZgJGEUq0mtMVXnDajHnestfkZ7WoYTXFYbCVa8vghXgbj0EZzp6q7gKDf9Rd9HaxZx'
        'apX5GqqRf62dwiHxL3YRJ5LbIB/xSfO1GoEZR55TQHeEff3PwH4M0ip8aC8rX3K2PFOv'
        'Cqpcj495OavfnlgT2otxLcqKHOnZyC1/cKvLpFjADDTbasbon42aCqcm116+2sNktwfo'
        '29ncTz7jawIZc4MR9DfYdA8aI/aZl5MbbKhLKHo='
    )
    key = '12345678812345678912345678912345'
    print('解密后')
    print(decrypt(data, key))
