from abc import ABC, abstractmethod
import sys


class NormalForm(ABC):
    def __init__(self) -> None:
        self.clauses: list[list[int]] = []

    def add_clause(self, clause: list[int]) -> None:
        for el in clause:
            if not el:
                raise ValueError("Variable number is 0")
        self.clauses.append(clause)

    @staticmethod
    def check_values(values: dict[int, int]) -> None:
        for key, val in values.items():
            if key < 1:
                raise ValueError("Key is less than 1")
            if val != 1 and val != 0:
                raise ValueError("Value should be 0 or 1")

    @abstractmethod
    def __call__(self, values: dict[int, int]) -> int:
        pass


class DNF(NormalForm):
    def __init__(self) -> None:
        super().__init__()

    def __call__(self, values: dict[int, int]) -> int:
        self.check_values(values)
        for clause in self.clauses:
            clause_value = 1
            for el in clause:
                index = abs(el)
                if index not in values:
                    raise ValueError(f"Variable {index} is not found")
                val = values[index]
                if el < 0:
                    clause_value &= 1 - val
                else:
                    clause_value &= val
            if clause_value:
                return 1
        return 0


class CNF(NormalForm):
    def __init__(self) -> None:
        super().__init__()

    def __call__(self, values: dict[int, int]) -> int:
        self.check_values(values)
        for clause in self.clauses:
            clause_value = 0
            for el in clause:
                index = abs(el)
                if index not in values:
                    raise ValueError(f"Variable {index} is not found")
                val = values[index]
                if el < 0:
                    clause_value |= 1 - val
                else:
                    clause_value |= val
            if not clause_value:
                return 0
        return 1


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
