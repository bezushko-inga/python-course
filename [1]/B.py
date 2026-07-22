def main() -> None:
    """The area of the triangle is {answer}"""
    a, b, c = [0, 0], [0, 0], [0, 0]
    a[0], a[1] = map(int, input().split())
    b[0], b[1] = map(int, input().split())
    c[0], c[1] = map(int, input().split())
    area = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    print(f"The area of the triangle is {area}")


if __name__ == "__main__":
    main()
