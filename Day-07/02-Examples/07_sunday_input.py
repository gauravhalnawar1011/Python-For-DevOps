"""Print Sunday only when the user enters Sunday."""


def main():
    day = input("Enter a day: ").strip().lower()
    if day == "sunday":
        print("Sunday")


if __name__ == "__main__":
    main()
