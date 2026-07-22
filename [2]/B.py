from typing import TypeAlias, Union
import json

RecursiveList: TypeAlias = list[Union[int, "RecursiveList"]]


def expand(rlist: RecursiveList) -> list[int]:
    expanded: list[int] = []
    for el in rlist:
        if isinstance(el, int):
            expanded.append(el)
        else:
            expanded = expanded + expand(el)
    return expanded


def main() -> None:
    l: RecursiveList = json.loads(input())
    print(expand(l))


if __name__ == "__main__":
    main()
