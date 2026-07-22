import os


def main() -> None:
    root = input().strip()
    dir1st = input().strip()
    dir2nd = input().strip()
    path = os.path.join(root, dir1st, dir2nd)
    print(path)


if __name__ == "__main__":
    main()
