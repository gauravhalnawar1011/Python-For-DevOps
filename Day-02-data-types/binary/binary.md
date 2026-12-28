# Binary types (`bytes`, `bytearray`, `memoryview`)

> Python for DevOps & MLOps | Beginner to intermediate

## Overview

Bytes represent raw byte values (0–255), bytearray supports in-place edits, and memoryview exposes buffer data without necessarily copying it. Text and bytes are distinct.

**Types / module:** `bytes, bytearray, memoryview`

[Back to course index](../README.md) · [Run the examples](binary_examples.py)

## 1. Bytes and indexing

Indexing bytes yields an integer; slicing yields bytes.

```python
payload = b"HELLO"
print(payload, payload[0], payload[:2])
print(len(payload), type(payload))
```

**Expected output:**

```text
b'HELLO' 72 b'HE'
5 <class 'bytes'>
```

## 2. UTF-8 encode and decode

Encoding maps text to bytes; decoding reverses it using the correct encoding.

```python
text = "Pune, नमस्ते"
payload = text.encode("utf-8")
print(payload.hex())
print(payload.decode("utf-8"))
```

**Expected output:**

```text
50756e652c20e0a4a8e0a4aee0a4b8e0a58de0a4a4e0a587
Pune, नमस्ते
```

## 3. Bytearray mutation

Use bytearray when byte changes are needed.

```python
buffer = bytearray(b"abc")
buffer[0] = 65
print(buffer)
print(bytes(buffer))
```

**Expected output:**

```text
bytearray(b'Abc')
b'Abc'
```

## 4. Memoryview

The view shares the underlying buffer; tobytes creates a copy.

```python
buffer = bytearray(b"abc")
with memoryview(buffer) as view:
    view[1] = 66
    print(view.tobytes())
print(buffer)
```

**Expected output:**

```text
b'aBc'
bytearray(b'aBc')
```

## 5. Hex representation

Hexadecimal text is a display representation, not encryption.

```python
payload = bytes.fromhex("41 42 43")
print(payload)
print(payload.hex())
```

**Expected output:**

```text
b'ABC'
414243
```

## 6. DevOps: hash artifact bytes

A checksum can verify integrity against a trusted digest; it does not authenticate an untrusted source by itself.

```python
import hashlib
artifact = b"example artifact"
print(hashlib.sha256(artifact).hexdigest())
```

**Expected output:**

```text
e3ec35651696d0610c0d80a7c228f80f3480f3420b55dda5af71d040ab845e94
```

## Best practices

- Use explicit encoding for text boundaries.
- Never confuse bytes with decoded strings.
- Avoid printing secrets or binary credentials.

## Practice exercises

- [ ] Encode and decode a Unicode server label.
- [ ] Modify a bytearray and convert it back to bytes.
- [ ] Compute a SHA-256 digest for sample bytes.

## Run this lesson

From the course root:

```bash
python3 binary/binary_examples.py
```

## Official references

- [Python reference for this topic](https://docs.python.org/3.13/library/stdtypes.html#binary-sequence-types-bytes-bytearray-memoryview)
- [Built-in functions](https://docs.python.org/3.13/library/functions.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)
