import sys
from functools import lru_cache

sys.setrecursionlimit(2000)


@lru_cache(maxsize=1000)
def binomial_coef(n: int, k: int) -> int:
    if k == 0 or k == n:
        return 1
    c = binomial_coef(n - 1, k) + binomial_coef(n - 1, k - 1)
    return c


def main() -> None:
    n, k = map(int, input().split())
    print(binomial_coef(n, k))


if __name__ == "__main__":
    main()
