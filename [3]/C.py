from collections.abc import Generator
import sys


def repeat() -> Generator[str, str, None]:
    count = 1
    s = yield ""
    while True:
        s = yield s * count
        count += 1


def main() -> None:
    repeater = repeat()
    next(repeater)
    for line in sys.stdin:
        line = line.strip()
        print(repeater.send(line))


if __name__ == "__main__":
    main()
