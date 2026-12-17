import timeit
from collections import deque
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


SIZES = (10_000, 100_000)


def bench_queue(n: int) -> tuple[float, float]:
    """Сравнивает list.pop(0) и deque.popleft() при n извлечениях."""
    lst = list(range(n))
    dq = deque(range(n))

    def pop_list():
        return lst.pop(0)

    def pop_deque():
        return dq.popleft()

    t_list = timeit.timeit(pop_list, number=n)
    t_deque = timeit.timeit(pop_deque, number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """Сравнивает list.insert(0, x) и ll_prepend при n вставках в начало."""
    def prepend_list():
        lst = []
        for i in range(n):
            lst.insert(0, i)
        return lst

    def prepend_ll():
        head = None
        for i in range(n):
            head = ll_prepend(head, i)
        return head

    t_list = timeit.timeit(prepend_list, number=1)
    t_ll = timeit.timeit(prepend_ll, number=1)
    return t_list, t_ll


def run() -> list[tuple[str, int, float, float, float]]:
    """Запускает все бенчмарки и возвращает строки таблицы."""
    results: list[tuple[str, int, float, float, float]] = []

    for n in SIZES:
        t_list, t_deque = bench_queue(n)
        ratio = t_list / t_deque if t_deque else float("inf")
        results.append(("queue_pop", n, t_list, t_deque, ratio))

    for n in SIZES:
        t_list, t_ll = bench_prepend(n)
        ratio = t_list / t_ll if t_ll else float("inf")
        results.append(("prepend", n, t_list, t_ll, ratio))

    return results


def print_table(results: list[tuple[str, int, float, float, float]]) -> None:
    """Выводит результаты в виде таблицы."""
    print(f"{'benchmark':<12} {'n':>7} {'list_time':>12} {'opt_time':>12} {'ratio':>8}")
    print("-" * 55)
    for name, n, t_list, t_opt, ratio in results:
        print(f"{name:<12} {n:>7} {t_list:>12.6f} {t_opt:>12.6f} {ratio:>8.2f}x")


def save_csv(results: list[tuple[str, int, float, float, float]], path: str | Path) -> None:
    """Сохраняет результаты в CSV через write_csv из ЛР4."""
    rows = [
        (name, str(n), f"{t_list:.6f}", f"{t_opt:.6f}", f"{ratio:.2f}")
        for name, n, t_list, t_opt, ratio in results
    ]
    write_csv(rows, path, header=("benchmark", "n", "list_time", "opt_time", "ratio"))


def main() -> None:
    results = run()
    print_table(results)
    output_path = Path("data/lab10/bench.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    save_csv(results, output_path)
    print(f"\nСохранено: {output_path}")


if __name__ == "__main__":
    main()
