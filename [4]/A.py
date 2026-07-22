import calendar
from datetime import datetime, date
import sys


def main() -> None:
    lines = sys.stdin.read().strip().split()
    today = datetime.strptime(lines[2], "%d.%m.%Y").date()
    nearest = 367
    for d in lines[3:]:
        birthday = datetime.strptime(d, "%d.%m.%Y").date()
        day = birthday.day
        month = birthday.month
        if day == 29 and month == 2:
            if not calendar.isleap(today.year):
                birthday = date(today.year, 3, 1)
            else:
                birthday = date(today.year, month, day)
            if birthday < today:
                if not calendar.isleap(today.year + 1):
                    birthday = date(today.year + 1, 3, 1)
                else:
                    birthday = date(today.year + 1, month, day)
        else:
            birthday = date(today.year, month, day)
            if birthday < today:
                birthday = date(today.year + 1, month, day)
        nearest = min(nearest, (birthday - today).days)

    print(nearest)


if __name__ == "__main__":
    main()
