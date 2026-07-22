from collections.abc import Generator, Iterable
import json
import sys
from typing import TextIO, TypeVar

Type = TypeVar("Type")


def read_tsv(table: TextIO) -> Generator[dict[str, str], None, None]:
    header = table.readline().strip().split("\t")
    for row in table:
        elements = row.strip().split("\t")
        yield {key: el for key, el in zip(header, elements)}


def make_batches(n: int, data: Iterable[Type]) -> Generator[list[Type], None, None]:
    batch: list[Type] = []
    for d in data:
        batch.append(d)
        if len(batch) == n:
            yield batch
            batch = []
    if len(batch) != 0:
        yield batch


def main() -> None:
    rows = read_tsv(sys.stdin)
    batches = make_batches(4, rows)
    for batch in batches:
        print(json.dumps(batch))


if __name__ == "__main__":
    main()
