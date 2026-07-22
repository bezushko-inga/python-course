from collections import defaultdict
from dataclasses import dataclass
import json
import sys


@dataclass
class StudentDepartment:
    student: str
    department: str


@dataclass
class StudentGrade:
    student: str
    grade: float


class Stats:
    def __init__(self) -> None:
        self.summa: float = 0.0
        self.count: int = 0

    def add(self, grade: float) -> None:
        self.summa += grade
        self.count += 1

    @property
    def average(self) -> float:
        return self.summa / self.count


def main() -> None:
    departments: list[StudentDepartment] = []
    grades: list[StudentGrade] = []

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        data: dict[str, str | float] = json.loads(line)
        if "department" in data:
            departments.append(
                StudentDepartment(str(data["student"]), str(data["department"]))
            )
        else:
            grades.append(StudentGrade(str(data["student"]), float(data["grade"])))

    students: dict[str, str] = {}
    stats: defaultdict[str, Stats] = defaultdict(Stats)

    for rec in departments:
        students[rec.student] = rec.department
    for rec in grades:
        department = students[rec.student]
        stats[department].add(rec.grade)
    for department in sorted(stats):
        print(stats[department].average)


if __name__ == "__main__":
    main()
