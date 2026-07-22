from collections.abc import Callable
import sys
from typing import ParamSpec, TypeVar

Param = ParamSpec("Param")
Type = TypeVar("Type")


def decorator(out: str) -> Callable[[Callable[Param, Type]], Callable[Param, Type]]:
    def decorate(f: Callable[Param, Type]) -> Callable[Param, Type]:
        def wrapper(*args: Param.args, **kwargs: Param.kwargs) -> Type:
            for i, arg in enumerate(args):
                print(f"{i}: {arg}")
            res = f(*args, **kwargs)
            print(f"{out}: {res}")
            return res

        return wrapper

    return decorate


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
