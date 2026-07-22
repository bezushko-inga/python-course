from math import log2
import sys
from typing import Literal

BooleanVector = list[Literal[0, 1]]


class BooleanFunction:
    def __init__(self, truth_table: BooleanVector) -> None:
        if len(truth_table) & (len(truth_table) - 1) or len(truth_table) == 0:
            raise ValueError("Truth table length is not a power of two")
        self.truth_table = truth_table

    def __str__(self) -> str:
        arity = int(log2(len(self.truth_table)))
        vars = ", ".join(("x" + str(i)) for i in range(1, arity + 1))
        vals = ", ".join(str(val) for val in self.truth_table)
        return f"f({vars}) = ({vals})"

    def __call__(self, values: BooleanVector) -> Literal[0, 1]:
        arity = int(log2(len(self.truth_table)))
        if arity != len(values):
            raise ValueError("Arity mismatch")
        index = 0
        for val in values:
            index = index * 2 + val
        return self.truth_table[index]

    def __add__(self, other: "BooleanFunction") -> "BooleanFunction":
        if len(self.truth_table) != len(other.truth_table):
            raise ValueError("Arity mismatch")
        return BooleanFunction(
            [((x + y) % 2) for x, y in zip(self.truth_table, other.truth_table)]
        )

    def __mul__(self, other: "BooleanFunction") -> "BooleanFunction":
        if len(self.truth_table) != len(other.truth_table):
            raise ValueError("Arity mismatch")
        return BooleanFunction(
            [(x * y) for x, y in zip(self.truth_table, other.truth_table)]
        )


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
