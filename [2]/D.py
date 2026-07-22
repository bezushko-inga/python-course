from collections import Counter


def main() -> None:
    mashcount = Counter(w for w in input().lower().split())
    mashwords: list[str] = [word for word, count in mashcount.items() if count == 2]
    print(" ".join(sorted(mashwords)))


if __name__ == "__main__":
    main()
