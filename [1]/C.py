def is_prime(n: int) -> bool:
    """Is the number prime?"""
    if n < 2:
        return False
    if n == 2:
        return True
    if not n % 2:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if not n % i:
            return False
    return True


def main() -> None:
    try:
        while True:
            n = int(input())
            if is_prime(n):
                print(f"{n} is prime")
            else:
                print(f"{n} is not prime")
    except EOFError:
        pass


if __name__ == "__main__":
    main()
