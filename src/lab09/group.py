import csv
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path: str | Path) -> None:
    """Создаёт пустое хранилище с заголовком, если файла ещё нет."""
    path = Path(path)
    if not path.exists():
        write_csv([], path, header=HEADER)


def load_students(path: str | Path) -> list[dict]:
    """Загружает и проверяет все записи студентов из CSV."""
    path = Path(path)
    ensure_storage(path)
    students = []

    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(HEADER):
            raise ValueError(
                f"CSV: ожидается заголовок {','.join(HEADER)}"
            )

        for row in reader:
            try:
                row["gpa"] = float(row["gpa"])
                student = student_from_dict(row)
            except (TypeError, ValueError) as exc:
                raise ValueError(
                    f"CSV: ошибка в строке {reader.line_num}: {exc}"
                ) from exc
            students.append(student)

    return students


def save_students(path: str | Path, students: list[dict]) -> None:
    """Проверяет записи и полностью перезаписывает CSV-файл."""
    path = Path(path)
    normalized = [student_from_dict(student) for student in students]
    ensure_storage(path)

    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(normalized)


def add_student(path: str | Path, student: dict) -> None:
    """Добавляет корректную запись студента в конец хранилища."""
    validate_student(student)
    students = load_students(path)
    students.append(student_from_dict(student))
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """Возвращает всех студентов, при необходимости сортируя по ФИО или GPA."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("sort_by: допустимы только None, 'fio' и 'gpa'")

    students = load_students(path)
    if sort_by == "fio":
        return sorted(students, key=lambda student: student["fio"].casefold())
    if sort_by == "gpa":
        return sorted(students, key=lambda student: student["gpa"])
    return students


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Ищет подстроку в ФИО без учёта регистра."""
    substr = substr.casefold()
    return [
        student
        for student in load_students(path)
        if substr in student["fio"].casefold()
    ]


def remove_student(path: str | Path, fio: str) -> int:
    """Удаляет все записи с указанным ФИО и возвращает их количество."""
    students = load_students(path)
    remaining = [student for student in students if student["fio"] != fio]
    removed = len(students) - len(remaining)
    if removed:
        save_students(path, remaining)
    return removed


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """Обновляет первую запись с указанным ФИО и проверяет результат."""
    unknown = set(fields) - set(STUDENT_FIELDS)
    if unknown:
        raise KeyError(f"неизвестные поля: {', '.join(sorted(unknown))}")

    students = load_students(path)
    for index, student in enumerate(students):
        if student["fio"] == fio:
            updated = {**student, **fields}
            students[index] = student_from_dict(updated)
            save_students(path, students)
            return True
    return False
