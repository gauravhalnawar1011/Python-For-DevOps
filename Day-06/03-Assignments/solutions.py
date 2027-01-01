"""Reference solutions for the Day 06 assignment."""


def main():
    a, b = 10, 5
    print("Task 1:", a + b, a - b, a * b, a / b, a // b, a % b, 2 ** 3)
    try:
        print(a / 0)
    except ZeroDivisionError:
        print("Cannot divide by zero")

    print("Task 2:", a < b, a > b, a <= b, a >= b, a == b, a != b)
    x, y = True, False
    print("Task 3:", x and y, x or y, not x, not y)

    total = 10
    total += 5
    total -= 3
    total *= 2
    total /= 4
    print("Task 4:", total)

    print("Task 5:", 5 & 3, 5 | 3, 5 ^ 3, ~5, 5 << 1, 5 >> 1)
    original = [1, 2, 3, 4, 5]
    alias = original
    copy = original.copy()
    print("Task 6:", alias is original, copy is original, copy == original,
          3 in original, 6 not in original)
    print("Task 7:", 5 + 3 * 2, (5 + 3) * 2, 2 ** 3 ** 2,
          -2 ** 2, (-2) ** 2)

    used_gib, total_gib = 85, 100
    if total_gib <= 0 or not 0 <= used_gib <= total_gib:
        raise ValueError("Invalid capacity")
    usage = used_gib / total_gib * 100
    status = "CRITICAL" if usage >= 90 else (
        "WARNING" if usage >= 80 else "NORMAL"
    )
    print(f"Task 8: {usage:.1f}%, {status}")

    allowed = {"dev", "staging", "production"}
    cases = [
        (True, True, False, "dev"),
        (False, True, False, "dev"),
        (True, True, True, "dev"),
        (True, True, False, "qa"),
    ]
    results = [
        tests and scan and not maintenance and env in allowed
        for tests, scan, maintenance, env in cases
    ]
    print("Task 9:", results)


if __name__ == "__main__":
    main()
