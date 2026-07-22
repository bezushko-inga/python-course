from abc import abstractmethod
import sys


class MetricBase:
    @abstractmethod
    def calculate(self, a: list[float], b: list[float]) -> float:
        pass

    @staticmethod
    def create(metric: str) -> "MetricBase":
        match metric:
            case "euclidean":
                return EuclideanMetric()
            case "manhattan":
                return ManhattanMetric()
            case _:
                raise ValueError("Unknown metric")


class EuclideanMetric(MetricBase):
    def calculate(self, a: list[float], b: list[float]) -> float:
        return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5


class ManhattanMetric(MetricBase):
    def calculate(self, a: list[float], b: list[float]) -> float:
        return sum(abs(x - y) for x, y in zip(a, b))


def read_vector() -> list[float]:
    return list(map(float, sys.stdin.readline().split()))


def main() -> None:
    metric = sys.stdin.readline().strip()
    a, b = read_vector(), read_vector()
    Metric = MetricBase.create(metric)
    answer = Metric.calculate(a, b)
    print(answer)


if __name__ == "__main__":
    main()
