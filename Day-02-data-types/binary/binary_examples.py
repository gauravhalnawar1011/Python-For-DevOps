"""Binary types (`bytes`, `bytearray`, `memoryview`): standalone practice examples."""

def example_01():
    """Bytes and indexing."""
    payload = b"HELLO"
    print(payload, payload[0], payload[:2])
    print(len(payload), type(payload))


def example_02():
    """UTF-8 encode and decode."""
    text = "Pune"
    payload = text.encode("utf-8")
    print(payload.hex())
    print(payload.decode("utf-8"))


def example_03():
    """Bytearray mutation."""
    buffer = bytearray(b"abc")
    buffer[0] = 65
    print(buffer)
    print(bytes(buffer))


def example_04():
    """Memoryview."""
    buffer = bytearray(b"abc")
    with memoryview(buffer) as view:
        view[1] = 66
        print(view.tobytes())
    print(buffer)


def example_05():
    """Hex representation."""
    payload = bytes.fromhex("41 42 43")
    print(payload)
    print(payload.hex())


def example_06():
    """DevOps: hash artifact bytes."""
    import hashlib
    artifact = b"example artifact"
    print(hashlib.sha256(artifact).hexdigest())


if __name__ == "__main__":
    print("\n--- 1. Bytes and indexing ---")
    example_01()
    print("\n--- 2. UTF-8 encode and decode ---")
    example_02()
    print("\n--- 3. Bytearray mutation ---")
    example_03()
    print("\n--- 4. Memoryview ---")
    example_04()
    print("\n--- 5. Hex representation ---")
    example_05()
    print("\n--- 6. DevOps: hash artifact bytes ---")
    example_06()
