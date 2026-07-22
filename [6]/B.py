import sys

# я намучилась с попытками найти и исправить ошибку в 5 утра,
# которая возникала из-за того, как хранятся вещественные
# числа в памяти, поэтому получилось миллиард посылок((
OK = 366
PEAK = 400


class CovidSimulator:
    def __init__(self, duration: int, temp: float) -> None:
        self.duration = duration
        self.temp = int(round(temp * 10))
        self.current_day = 0

    def __iter__(self) -> "CovidSimulator":
        self.current_day = 0
        return self

    def __next__(self) -> float:
        if self.current_day >= self.duration:
            raise StopIteration

        self.current_day += 1

        if self.current_day == 1 or self.current_day == self.duration:
            return OK / 10

        mid = min(
            (PEAK - OK) // self.temp if self.temp > 0 else 0,
            (self.duration - 1) // 2,
        )

        if self.current_day <= mid + 1:
            temperature = OK + (self.current_day - 1) * self.temp
        elif self.current_day > self.duration - mid:
            temperature = OK + (self.duration - self.current_day) * self.temp
        else:
            temperature = OK + mid * self.temp

        return temperature / 10


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
