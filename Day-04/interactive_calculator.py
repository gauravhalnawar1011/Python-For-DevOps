from calculator import add, divide, multiply, subtract


def main() -> None:
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
        print("Addition:", add(first, second))
        print("Subtraction:", subtract(first, second))
        print("Multiplication:", multiply(first, second))
        print("Division:", divide(first, second))
    except ValueError as exc:
        print(f"Invalid input: {exc}")


if __name__ == "__main__":
    main()