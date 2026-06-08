"""Unit tests for AES ECB encryption/decryption module."""
import pytest
from aes_encrypt import add_to_16, encrypt, decrypt


class TestAddTo16:
    """Tests for the PKCS padding helper."""

    def test_already_16_bytes(self):
        result = add_to_16("a" * 16)
        assert len(result) == 16

    def test_less_than_16_bytes(self):
        result = add_to_16("hello")
        assert len(result) == 16

    def test_padding_uses_null_bytes(self):
        result = add_to_16("hi")
        assert result == b"hi" + b"\x00" * 14

    def test_17_bytes_padded_to_32(self):
        result = add_to_16("a" * 17)
        assert len(result) == 32

    def test_empty_string(self):
        result = add_to_16("")
        # Empty string has len 0, which is already divisible by 16
        assert len(result) % 16 == 0

    def test_returns_bytes(self):
        result = add_to_16("test")
        assert isinstance(result, bytes)

    def test_32_bytes_no_padding(self):
        result = add_to_16("a" * 32)
        assert len(result) == 32

    def test_exact_multiples(self):
        for n in [16, 32, 48, 64]:
            result = add_to_16("x" * n)
            assert len(result) == n


class TestAESEncrypt:
    """Tests for AES ECB encrypt function."""

    def test_encrypt_returns_string(self):
        result = encrypt("my_secret_key!!", "hello world")
        assert isinstance(result, str)

    def test_encrypt_returns_base64(self):
        import base64
        result = encrypt("1234567890123456", "test data here!!")
        # Strip whitespace (encodebytes adds newlines)
        cleaned = result.strip()
        base64.b64decode(cleaned)

    def test_encrypt_deterministic(self):
        key = "deterministic_k!"
        text = "same text"
        r1 = encrypt(key, text)
        r2 = encrypt(key, text)
        assert r1 == r2

    def test_encrypt_different_keys(self):
        text = "plaintext"
        r1 = encrypt("key_one_1234567!", text)
        r2 = encrypt("key_two_1234567!", text)
        assert r1 != r2


class TestAESDecrypt:
    """Tests for AES ECB decrypt function."""

    def test_roundtrip_short_text(self):
        key = "my_aes_key_16!!!"
        plaintext = "hello"
        encrypted = encrypt(key, plaintext)
        decrypted = decrypt(key, encrypted)
        assert decrypted == plaintext

    def test_roundtrip_exact_16_bytes(self):
        key = "exact_sixteen_k!"
        plaintext = "1234567890123456"
        encrypted = encrypt(key, plaintext)
        decrypted = decrypt(key, encrypted)
        assert decrypted == plaintext

    def test_roundtrip_long_text(self):
        key = "long_text_key!!!"
        plaintext = "This is a longer piece of text that exceeds 16 bytes"
        encrypted = encrypt(key, plaintext)
        decrypted = decrypt(key, encrypted)
        assert decrypted == plaintext

    def test_roundtrip_numbers(self):
        key = "numeric_key!!!!!"
        plaintext = "9876543210"
        encrypted = encrypt(key, plaintext)
        decrypted = decrypt(key, encrypted)
        assert decrypted == plaintext

    def test_roundtrip_special_chars(self):
        key = "special_chars_k!"
        plaintext = "!@#$%^&*()"
        encrypted = encrypt(key, plaintext)
        decrypted = decrypt(key, encrypted)
        assert decrypted == plaintext

    def test_decrypt_wrong_key_fails(self):
        key = "correct_key!!!!!"
        plaintext = "secret"
        encrypted = encrypt(key, plaintext)
        # Wrong key should produce garbage or raise an error
        try:
            wrong_decrypted = decrypt("wrong_key!!!!!!!", encrypted)
            assert wrong_decrypted != plaintext
        except (UnicodeDecodeError, ValueError):
            # Expected: wrong key produces invalid bytes that can't decode
            pass
