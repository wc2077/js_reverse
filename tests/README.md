# Unit Tests

Unit tests for the crypto and utility modules in this repository.

## Covered Modules

| Module | Location | Description |
|--------|----------|-------------|
| `rc4_encrypt.py` | 猿人学习63-RC4 | RC4 stream cipher encrypt/decrypt |
| `aes_encrypt.py` | 猿人学习60-DES | AES-ECB encrypt/decrypt |
| `my_base64.py` | 夜幕-15-Base64 | Custom Base64 with randomized charset |
| `jsvmp/demo.js` | jsvmp/ | JS Virtual Machine Protection interpreter |

## Running Tests

### Python tests (pytest)

```bash
pip install pytest pycryptodome rsa
python -m pytest tests/ -v
```

### JavaScript tests (Node.js)

```bash
node tests/test_jsvmp.js
```

## Test Coverage Summary

- **RC4**: 12 tests covering encrypt, decrypt, roundtrip, edge cases
- **AES-ECB**: 18 tests covering padding, encrypt, decrypt, roundtrip
- **Custom Base64**: 14 tests covering encode, decode, charset randomization
- **JSVMP**: 16 assertions covering all 3 VM instructions (110, 66, 88)
