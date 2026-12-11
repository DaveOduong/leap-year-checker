def is_leap_year(year: int) -> bool:
    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)


def main() -> None:
    raw = input("Enter a year: ").strip()
    try:
        year = int(raw)
    except ValueError:
        print("Please enter a valid whole number.")
        return

    if is_leap_year(year):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")


if __name__ == "__main__":
    main()
