import json


def list_to_dict(lst: list[str]) -> dict[str, str]:
    return {el: str(int(el) ** 2) for el in lst if el.isdigit()}


def main() -> None:
    lst: list[str] = json.loads(input())
    d: dict[str, str] = list_to_dict(lst)
    print(json.dumps(d))


if __name__ == "__main__":
    main()
