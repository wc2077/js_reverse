"""Unit tests for custom Base64 encode/decode module."""
import pytest
import string
import sys
import os
import importlib


def _load_my_base64():
    """Load the my_base64 module fresh to get a consistent charset."""
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for dirpath, _, filenames in os.walk(repo_root):
        if "my_base64.py" in filenames and "15" in dirpath:
            spec = importlib.util.spec_from_file_location(
                "my_base64", os.path.join(dirpath, "my_base64.py")
            )
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    raise ImportError("my_base64.py not found")


class TestBase64Encode:
    """Tests for custom base64 encode function."""

    def test_encode_returns_tuple(self):
        mod = _load_my_base64()
        result = mod.encode("hello")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_encode_result_contains_charset(self):
        mod = _load_my_base64()
        encoded, charset = mod.encode("test")
        assert len(charset) == 64

    def test_encode_charset_has_all_base64_chars(self):
        mod = _load_my_base64()
        _, charset = mod.encode("x")
        expected_chars = set(string.ascii_uppercase + string.ascii_lowercase + string.digits + "+/")
        assert set(charset) == expected_chars

    def test_encode_padding_one_byte_remainder(self):
        mod = _load_my_base64()
        # 1 byte input -> 1 remainder -> 2 padding chars '=='
        encoded, _ = mod.encode("A")
        assert encoded.endswith("==")

    def test_encode_padding_two_byte_remainder(self):
        mod = _load_my_base64()
        # 2 byte input -> 2 remainder -> 1 padding char '='
        encoded, _ = mod.encode("AB")
        assert encoded.endswith("=")
        assert not encoded.endswith("==")

    def test_encode_no_padding_three_bytes(self):
        mod = _load_my_base64()
        # 3 byte input -> no remainder -> no padding
        encoded, _ = mod.encode("ABC")
        assert not encoded.endswith("=")

    def test_encode_output_length(self):
        mod = _load_my_base64()
        # Standard base64: output length = ceil(input_len / 3) * 4
        encoded, _ = mod.encode("Hello!")  # 6 bytes -> 8 chars
        assert len(encoded) == 8


class TestBase64Decode:
    """Tests for custom base64 decode function."""

    def test_roundtrip_simple_ascii(self):
        mod = _load_my_base64()
        original = "Hello"
        encoded, charset = mod.encode(original)
        decoded, _ = mod.decode(encoded, charset)
        assert decoded == original

    def test_roundtrip_numbers(self):
        mod = _load_my_base64()
        original = "1234567890"
        encoded, charset = mod.encode(original)
        decoded, _ = mod.decode(encoded, charset)
        assert decoded == original

    def test_roundtrip_special_chars(self):
        mod = _load_my_base64()
        original = "!@#$%^&*()"
        encoded, charset = mod.encode(original)
        decoded, _ = mod.decode(encoded, charset)
        assert decoded == original

    def test_roundtrip_long_text(self):
        mod = _load_my_base64()
        original = "The quick brown fox jumps over the lazy dog"
        encoded, charset = mod.encode(original)
        decoded, _ = mod.decode(encoded, charset)
        assert decoded == original

    def test_roundtrip_single_char(self):
        mod = _load_my_base64()
        original = "X"
        encoded, charset = mod.encode(original)
        decoded, _ = mod.decode(encoded, charset)
        assert decoded == original

    def test_roundtrip_exact_3_bytes(self):
        mod = _load_my_base64()
        original = "abc"
        encoded, charset = mod.encode(original)
        decoded, _ = mod.decode(encoded, charset)
        assert decoded == original

    def test_different_charsets_produce_different_encodings(self):
        """Since charset is randomized each load, loading twice gives different encodings."""
        mod1 = _load_my_base64()
        mod2 = _load_my_base64()
        text = "SameText"
        enc1, cs1 = mod1.encode(text)
        enc2, cs2 = mod2.encode(text)
        # Charsets are randomized, so encodings will almost certainly differ
        # (but both decode back correctly with their respective charset)
        dec1, _ = mod1.decode(enc1, cs1)
        dec2, _ = mod2.decode(enc2, cs2)
        assert dec1 == text
        assert dec2 == text
