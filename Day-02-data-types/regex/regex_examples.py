"""Regular expressions (bonus): standalone practice examples."""

def example_01():
    """Search and match."""
    import re
    text = "The quick brown fox"
    match = re.search(r"brown", text)
    print(match.group() if match else "Not found")
    print(bool(re.match(r"quick", text)))
    print(bool(re.match(r"The", text)))


def example_02():
    """Full match and character classes."""
    import re
    print(bool(re.fullmatch(r"web[0-9]+", "web01")))
    print(bool(re.fullmatch(r"web[0-9]+", "web01-extra")))


def example_03():
    """Find all and groups."""
    import re
    log = "HTTP 503; HTTP 200; HTTP 500"
    print(re.findall(r"HTTP ([0-9]{3})", log))


def example_04():
    """Substitution and splitting."""
    import re
    print(re.sub(r"brown", "red", "brown fox, brown dog"))
    print(re.split(r"[,;]", "apple,banana;orange,grape"))


def example_05():
    """Anchors and flags."""
    import re
    logs = "INFO Start\nERROR Failure\nINFO Retry"
    print(re.findall(r"^ERROR.*$", logs, re.MULTILINE))
    print(bool(re.search(r"error", "ERROR", re.IGNORECASE)))


def example_06():
    """DevOps: extract and validate IPv4 addresses."""
    import re
    import ipaddress
    log = "peer=10.0.1.20 bad=999.1.1.1"
    for candidate in re.findall(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b", log):
        try:
            print(ipaddress.IPv4Address(candidate))
        except ValueError:
            print("Invalid:", candidate)


def example_07():
    """DevOps: compile log pattern."""
    import re
    pattern = re.compile(r"^(INFO|ERROR) (.+)$")
    match = pattern.fullmatch("ERROR Service unavailable")
    if match:
        print(match.group(1), match.group(2))


if __name__ == "__main__":
    print("\n--- 1. Search and match ---")
    example_01()
    print("\n--- 2. Full match and character classes ---")
    example_02()
    print("\n--- 3. Find all and groups ---")
    example_03()
    print("\n--- 4. Substitution and splitting ---")
    example_04()
    print("\n--- 5. Anchors and flags ---")
    example_05()
    print("\n--- 6. DevOps: extract and validate IPv4 addresses ---")
    example_06()
    print("\n--- 7. DevOps: compile log pattern ---")
    example_07()
