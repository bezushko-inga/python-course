import json
import string


def get_tokens(s: str) -> list[str]:
    tokens: list[str] = []
    token: str = ""

    for ch in s:
        if ch in string.punctuation:
            if token and token not in tokens:
                tokens.append(token)
            token = ch
            if token and token not in tokens:
                tokens.append(token)
            token = ""
        elif ch != " ":
            token += ch
        else:
            if token and token not in tokens:
                tokens.append(token)
            token = ""
    if token and token not in tokens:
        tokens.append(token)
    token = ""
    return sorted(tokens)


def main() -> None:
    s: str = input()
    print(json.dumps(get_tokens(s)))


if __name__ == "__main__":
    main()
