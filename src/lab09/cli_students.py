import argparse
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)


def print_students(students: list[dict]) -> None:
    """Выводит каждого студента на отдельной строке."""
    for student in students:
        print(format_student(student))


def main() -> int:
    """Разбирает аргументы, выполняет подкоманду и возвращает код выхода."""
    parser = argparse.ArgumentParser(description="CSV-хранилище студентов (ЛР9)")
    parser.add_argument(
        "--db",
        default="data/lab09/students.csv",
        help="Путь к CSV-хранилищу (по умолчанию data/lab09/students.csv)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Добавить студента")
    add_parser.add_argument("--fio", required=True, help="ФИО студента")
    add_parser.add_argument(
        "--birthdate", required=True, help="Дата рождения в формате YYYY-MM-DD"
    )
    add_parser.add_argument("--group", required=True, help="Учебная группа")
    add_parser.add_argument("--gpa", required=True, type=float, help="Средний балл")

    list_parser = subparsers.add_parser("list", help="Показать всех студентов")
    list_parser.add_argument(
        "--sort", choices=("fio", "gpa"), help="Сортировка по ФИО или GPA"
    )

    find_parser = subparsers.add_parser("find", help="Найти студента по части ФИО")
    find_parser.add_argument("--q", required=True, help="Подстрока для поиска")

    remove_parser = subparsers.add_parser("remove", help="Удалить записи по ФИО")
    remove_parser.add_argument("--fio", required=True, help="Точное ФИО для удаления")

    update_parser = subparsers.add_parser("update", help="Обновить первую запись")
    update_parser.add_argument("--fio", required=True, help="ФИО искомого студента")
    update_parser.add_argument("--gpa", type=float, help="Новый средний балл")
    update_parser.add_argument("--group", help="Новая учебная группа")
    update_parser.add_argument("--birthdate", help="Новая дата рождения")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")
        elif args.command == "list":
            print_students(list_students(args.db, sort_by=args.sort))
        elif args.command == "find":
            print_students(find_students(args.db, args.q))
        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено записей: {removed}")
        elif args.command == "update":
            fields = {
                field: value
                for field, value in {
                    "gpa": args.gpa,
                    "group": args.group,
                    "birthdate": args.birthdate,
                }.items()
                if value is not None
            }
            if update_student(args.db, args.fio, **fields):
                print(f"Обновлено: {args.fio}")
            else:
                print(f"Ошибка: студент не найден: {args.fio}", file=sys.stderr)
                return 1
    except KeyError as exc:
        print(f"Ошибка: {exc.args[0]}", file=sys.stderr)
        return 1
    except (ValueError, OSError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
