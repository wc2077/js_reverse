"""Unit tests for RC4 encryption/decryption module."""
import pytest
from rc4_encrypt import encrypt, decrypt


class TestRC4Encrypt:
    """Tests for RC4 encrypt function."""

    def test_encrypt_returns_string(self):
        result = encrypt("hello", "secret_key")
        assert isinstance(result, str)

    def test_encrypt_returns_base64_encoded(self):
        import base64
        result = encrypt("test data", "mykey123")
        # Should be valid base64
        base64.b64decode(result)

    def test_encrypt_empty_string(self):
        result = encrypt("", "key")
        assert result == ""

    def test_encrypt_different_keys_produce_different_output(self):
        plaintext = "same plaintext"
        result1 = encrypt(plaintext, "key1")
        result2 = encrypt(plaintext, "key2")
        assert result1 != result2

    def test_encrypt_same_input_same_key_same_output(self):
        plaintext = "deterministic"
        key = "fixed_key"
        result1 = encrypt(plaintext, key)
        result2 = encrypt(plaintext, key)
        assert result1 == result2

    def test_encrypt_unicode_data(self):
        result = encrypt("你好世界", "unicode_key")
        assert isinstance(result, str)


class TestRC4Decrypt:
    """Tests for RC4 decrypt function."""

    def test_decrypt_returns_string(self):
        encrypted = encrypt("hello world", "key123")
        # Note: decrypt expects gbk decoding; for ASCII-only text this works
        result = decrypt(encrypted, "key123")
        assert isinstance(result, str)

    def test_roundtrip_ascii(self):
        key = "test_key_12345"
        plaintext = "Hello, World! 123"
        encrypted = encrypt(plaintext, key)
        decrypted = decrypt(encrypted, key)
        assert decrypted == plaintext

    def test_roundtrip_numbers(self):
        key = "number_key"
        plaintext = "1234567890"
        encrypted = encrypt(plaintext, key)
        decrypted = decrypt(encrypted, key)
        assert decrypted == plaintext

    def test_decrypt_wrong_key_gives_different_result(self):
        key = "correct_key"
        plaintext = "secret message"
        encrypted = encrypt(plaintext, key)
        # Decrypting with wrong key should not give original plaintext
        try:
            wrong_result = decrypt(encrypted, "wrong_key")
            assert wrong_result != plaintext
        except Exception:
            # May fail to decode with wrong key - that's acceptable
            pass

    def test_roundtrip_long_text(self):
        key = "long_text_key_for_testing"
        plaintext = "A" * 1000
        encrypted = encrypt(plaintext, key)
        decrypted = decrypt(encrypted, key)
        assert decrypted == plaintext

    def test_roundtrip_special_characters(self):
        key = "special_key"
        plaintext = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
        encrypted = encrypt(plaintext, key)
        decrypted = decrypt(encrypted, key)
        assert decrypted == plaintext
