import sys
from typing import Any


class FindLozhkin(type):
    def __new__(
        cls, name: str, bases: tuple[type, ...], namespace: dict[str, Any]
    ) -> type:
        if "lozhkin" not in namespace:
            raise TypeError("Очень плохой класс, в нём нет Ложкина")
        lozhkin: Any = namespace["lozhkin"]

        if callable(lozhkin):
            original = lozhkin

            def wrapped(*args: Any, **kwargs: Any) -> Any:
                print("Так сказать")
                return original(*args, **kwargs)

            namespace["lozhkin"] = wrapped

        elif isinstance(lozhkin, int):
            if lozhkin < 10**9:
                namespace["lozhkin"] = 10**9

        elif isinstance(lozhkin, str):
            namespace["lozhkin"] = "Так сказать, " + lozhkin

        return super().__new__(cls, name, bases, namespace)


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
