from collections.abc import Callable, Generator, Iterable
from itertools import chain, groupby
import json
import sys
from typing import Any

Record = dict[str, Any]
Records = Iterable[Record]
Mapper = Callable[[Record], Generator[Record, None, None]]
Reducer = Callable[[Any, Records], Generator[Record, None, None]]


def map_reduce(
    records: Records, key: str, mapper: Mapper, reducer: Reducer
) -> Generator[Record, None, None]:
    def get_key(record: Record) -> Any:
        return record[key]

    mapped = sorted(chain.from_iterable(map(mapper, records)), key=get_key)
    grouped = groupby(mapped, key=get_key)
    for k, rec in grouped:
        reduced = reducer(k, rec)
        yield from reduced


def mapper(record: Record) -> Generator[Record, None, None]:
    weight = record["weight"]
    for data in record["data"].split():
        yield {"data": data, "weight": weight}


def reducer(key: Any, records: Records) -> Generator[Record, None, None]:
    sum_weight = sum(record["weight"] for record in records)
    yield {"data": key, "weight": sum_weight}


def main() -> None:
    records = (json.loads(line.strip()) for line in sys.stdin)
    mapped_reduced = map_reduce(records, "data", mapper, reducer)
    for record in mapped_reduced:
        print(record["data"], record["weight"])


if __name__ == "__main__":
    main()
