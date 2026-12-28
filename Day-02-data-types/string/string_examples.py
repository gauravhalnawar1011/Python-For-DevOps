"""Strings (`str`): standalone practice examples."""

def example_01():
    """Creation, indexing and slicing."""
    text = "Python"
    print(text[0], text[-1], text[0:3], len(text))
    print('DevOps')
    print("""Cloud\nAutomation""")


def example_02():
    """Concatenation and repetition."""
    first = "Hello"
    second = "World"
    print(first + " " + second)
    print("-" * 10)


def example_03():
    """Case and replacement."""
    text = "Python is awesome"
    print(text.upper())
    print(text.lower())
    print(text.replace("awesome", "great"))
    print(text)


def example_04():
    """Splitting, joining and stripping."""
    text = "  web01,db01,api01  "
    servers = text.strip().split(",")
    print(servers)
    print(" | ".join(servers))
    print("  AWS  ".lstrip())
    print("  AWS  ".rstrip())


def example_05():
    """Search and membership."""
    log = "ERROR: connection failed"
    print("ERROR" in log)
    print(log.startswith("ERROR"))
    print(log.endswith("failed"))
    print(log.find("connection"))
    print(log.count("ERROR"))


def example_06():
    """Formatting and escapes."""
    server = "web01"
    port = 8080
    print(f"{server}:{port}")
    print("{}:{}".format(server, port))
    print("%s:%d" % (server, port))
    print("Name\tStatus\nweb01\tRunning")


def example_07():
    """Character checks."""
    print("8080".isdigit())
    print("DevOps".isalpha())
    print("web01".isalnum())


def example_08():
    """DevOps: extract IAM username."""
    arn = "arn:aws:iam::123456789012:user/developers/gaurav"
    print(arn.rsplit("/", 1)[-1])


def example_09():
    """Extract employee first name."""
    names = ["Gaurav Halnawar", "Priya Patil", "Rahul Sharma"]
    for name in names:
        print(name.split()[0])


if __name__ == "__main__":
    print("\n--- 1. Creation, indexing and slicing ---")
    example_01()
    print("\n--- 2. Concatenation and repetition ---")
    example_02()
    print("\n--- 3. Case and replacement ---")
    example_03()
    print("\n--- 4. Splitting, joining and stripping ---")
    example_04()
    print("\n--- 5. Search and membership ---")
    example_05()
    print("\n--- 6. Formatting and escapes ---")
    example_06()
    print("\n--- 7. Character checks ---")
    example_07()
    print("\n--- 8. DevOps: extract IAM username ---")
    example_08()
    print("\n--- 9. Extract employee first name ---")
    example_09()
