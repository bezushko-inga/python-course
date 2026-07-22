def main() -> None:
    """N -> HH:MM:SS"""
    n = int(input())
    hours = (n // 60) // 60
    minutes = (n // 60) % 60
    seconds = n % 60
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")


if __name__ == "__main__":
    main()
