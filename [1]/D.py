import sys
import math


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


def calc(*args: int, **kwargs: int) -> float | int:
    d = 1
    for x in args:
        d = x * d // gcd(d, x)
    if "log" in kwargs:
        return math.log(d, kwargs["log"])
    return d


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
