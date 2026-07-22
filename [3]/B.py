from collections.abc import Generator


def binary_tuples(n: int) -> Generator[list[int], None, None]:
    for x in range(2**n):
        bits: list[int] = []
        for i in range(n - 1, -1, -1):
            bit = (x >> i) & 1
            bits.append(bit)
        yield bits


def main() -> None:
    n = int(input())
    for t in binary_tuples(n):
        print("(" + ", ".join(map(str, t)) + ")")


if __name__ == "__main__":
    main()
