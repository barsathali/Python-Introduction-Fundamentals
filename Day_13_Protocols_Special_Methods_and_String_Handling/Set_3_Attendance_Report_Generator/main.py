from dataclasses import dataclass
from datetime import date

class Learner:
    def __init__(self, learner_id: str, name: str) -> None:
        self.learner_id = learner_id.strip().upper()
        self.name = " ".join(name.strip().split()).title()
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Learner):
            return NotImplemented
        return self.learner_id == other.learner_id
    def __hash__(self) -> int:
        return hash(self.learner_id)
    def __repr__(self) -> str:
        return f"Learner(learner_id={self.learner_id!r}, name={self.name!r})"
    @staticmethod
    def is_valid_id(value: str) -> bool:
        value = value.strip().upper()
        return len(value) == 4 and value.startswith("L") and value[1:].isdigit()
    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Learner":
        return cls(data["learner_id"], data["name"])

class Course:
    def __init__(self, course_code: str, title: str) -> None:
        self.course_code, self.title = course_code.strip().upper(), title.strip()
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Course):
            return NotImplemented
        return self.course_code == other.course_code
    def __hash__(self) -> int:
        return hash(self.course_code)
    def __repr__(self) -> str:
        return f"Course(course_code={self.course_code!r}, title={self.title!r})"

@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    date: str
    status: str
    course_code: str = "PY101"
    def __post_init__(self) -> None:
        status = self.status.strip().upper()
        if status not in {"P", "A"}:
            raise ValueError("status must be P or A")
        try:
            date.fromisoformat(self.date)
        except ValueError as exc:
            raise ValueError("date must be YYYY-MM-DD") from exc
        object.__setattr__(self, "learner_id", self.learner_id.strip().upper())
        object.__setattr__(self, "status", status)
        object.__setattr__(self, "course_code", self.course_code.strip().upper())

def parse_attendance_line(line: str) -> AttendanceRecord:
    # Given compact input: learner_id/nameYYYY-MM-DDP
    value = line.strip()
    if "/" not in value:
        raise ValueError("missing '/' separator")
    learner_id, detail = value.split("/", 1)
    if not Learner.is_valid_id(learner_id):
        raise ValueError("invalid learner ID")
    if len(detail) < 11:
        raise ValueError("line is too short for name, date and status")
    status, date_text, learner_name = detail[-1].upper(), detail[-11:-1], detail[:-11].strip()
    if not learner_name:
        raise ValueError("learner name is missing")
    if status not in {"P", "A"}:
        raise ValueError("status must be P or A")
    try:
        date.fromisoformat(date_text)
    except ValueError as exc:
        raise ValueError("date must be YYYY-MM-DD") from exc
    return AttendanceRecord(learner_id, date_text, status)

def create_report(course: Course, records: list[AttendanceRecord], learners: dict[str, Learner]) -> str:
    title = f"ATTENDANCE REPORT - {course.title}".center(66)
    header = f"{'Learner ID':<14}{'Learner Name':<28}{'Date':>14}{'Status':>10}"
    rows = []
    for record in records:
        learner = learners.get(record.learner_id)
        name = learner.name if learner else "Unknown"
        rows.append(f"{record.learner_id:<14}{name:<28}{record.date:>14}{record.status:>10}")
    present = sum(item.status == "P" for item in records)
    percent = present / len(records) * 100 if records else 0.0
    return "\n".join([title, "-" * 66, header, "-" * 66, *rows, "-" * 66, f"{'Attendance percentage':>54}: {percent:6.2f}%"])

def main() -> None:
    print("ATTENDANCE REPORT GENERATOR")
    asha = Learner.from_dict({"learner_id": "l101", "name": "Asha"})
    ravi = Learner("L102", "Ravi Das")
    course = Course("py101", "Python Foundations")
    learner_map = {asha: "Asha dictionary value", ravi: "Ravi dictionary value"}
    course_map = {course: "Python course dictionary value"}
    print(learner_map[Learner("L101", "Other Name")])
    print(course_map[Course("PY101", "Other title")])

    learners = {"L101": asha, "L102": ravi}
    source_lines = ["L101/Asha2024-03-01P", "L102/Ravi Das2024-03-01P", "L10X/Bad2024-03-01P", "L103/NoDateP", "L102/Ravi Das2024-03-01A"]
    records = []
    print("\nLINE VALIDATION")
    for line in source_lines:
        try:
            record = parse_attendance_line(line)
            records.append(record)
            print(f"VALID   {line} -> {record}")
        except ValueError as error:
            print(f"INVALID {line} -> {error}")

    print("\n" + create_report(course, records, learners))
    print("\nFROZEN RECORD")
    try:
        records[0].status = "A"
    except (AttributeError, TypeError) as error:
        print(f"Modification rejected: {type(error).__name__}")

if __name__ == "__main__":
    main()
