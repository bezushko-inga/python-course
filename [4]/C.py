import random
import string
import sys


def generate_password(
    n: int,
    digits: bool = False,
    uppercase_letters: bool = False,
    special_symbols: bool = False,
) -> str:
    password: list[str] = []
    all = string.ascii_lowercase
    password.append(random.choice(string.ascii_lowercase))
    if digits:
        all += string.digits
        password.append(random.choice(string.digits))
    if uppercase_letters:
        all += string.ascii_uppercase
        password.append(random.choice(string.ascii_uppercase))
    if special_symbols:
        all += string.punctuation
        password.append(random.choice(string.punctuation))
    if len(password) > n:
        raise ValueError("Not enough length")
    while len(password) < n:
        password.append(random.choice(all))
    random.shuffle(password)
    return "".join(password)


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
