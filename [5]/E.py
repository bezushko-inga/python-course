from abc import ABC, abstractmethod
import sys


class Object:
    def __init__(self, cost: int, income: int, square: int) -> None:
        self.cost = cost
        self.income = income
        self.square = square


class StrategyBase(ABC):
    def select(self, objects: list[Object], money: int) -> Object | None:
        objects = [ob for ob in objects if ob.cost <= money]
        selected = None
        for ob in objects:
            if not selected:
                selected = ob
            elif self.compare(ob, selected):
                selected = ob
        return selected

    @abstractmethod
    def compare(self, ob1: Object, ob2: Object) -> bool:
        pass


class StrategyIncome(StrategyBase):
    def compare(self, ob1: Object, ob2: Object) -> bool:
        ob1_income_ratio = ob1.income / ob1.cost
        ob2_income_ratio = ob2.income / ob2.cost
        if ob1_income_ratio != ob2_income_ratio:
            return ob1_income_ratio > ob2_income_ratio
        ob1_square_ratio = ob1.square / ob1.cost
        ob2_square_ratio = ob2.square / ob2.cost
        if ob1_square_ratio != ob2_square_ratio:
            return ob1_square_ratio > ob2_square_ratio
        return ob1.income > ob2.income


class StrategySquare(StrategyBase):
    def compare(self, ob1: Object, ob2: Object) -> bool:
        ob1_square_ratio = ob1.square / ob1.cost
        ob2_square_ratio = ob2.square / ob2.cost
        if ob1_square_ratio != ob2_square_ratio:
            return ob1_square_ratio > ob2_square_ratio
        ob1_income_ratio = ob1.income / ob1.cost
        ob2_income_ratio = ob2.income / ob2.cost
        if ob1_income_ratio != ob2_income_ratio:
            return ob1_income_ratio > ob2_income_ratio
        return ob1.income > ob2.income


class Context:
    def __init__(self, strategy: StrategyBase) -> None:
        self.strategy = strategy
        self.money = 0
        self.income = 0
        self.square = 0

    def set_strategy(self, strategy: StrategyBase) -> None:
        self.strategy = strategy

    def build_object(self, objects: list[Object]) -> None:
        ob = self.strategy.select(objects, self.money)
        if ob is not None:
            self.money -= ob.cost
            self.income += ob.income
            self.square += ob.square
            self.money += self.income
            print(
                f"Selected: ({ob.cost}, {ob.income}, {ob.square}), Money: {self.money}, Income: {self.income}, Square: {self.square}"
            )
            objects.remove(ob)


def main() -> None:
    m, n = map(int, sys.stdin.readline().split())
    objects: list[Object] = []
    for _ in range(n):
        cost, income, square = map(int, sys.stdin.readline().split())
        objects.append(Object(cost, income, square))
    st1, st2 = map(int, sys.stdin.readline().split())

    context = Context(StrategyIncome())
    context.money = m

    for _ in range(st1):
        context.build_object(objects)

    context.set_strategy(StrategySquare())
    for _ in range(st2):
        context.build_object(objects)


if __name__ == "__main__":
    main()
