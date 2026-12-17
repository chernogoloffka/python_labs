from collections import deque
from typing import Any


def stack_push(st: list, item: Any) -> None:
    """Добавляет элемент на вершину стека."""
    st.append(item)


def stack_pop(st: list) -> Any:
    """Снимает верхний элемент стека и возвращает его."""
    if not st:
        raise IndexError("pop from empty stack")
    return st.pop()


def stack_peek(st: list) -> Any | None:
    """Возвращает верхний элемент стека без удаления."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st: list) -> bool:
    """Возвращает True, если стек пуст."""
    return not st


def queue_enqueue(q: deque, item: Any) -> None:
    """Добавляет элемент в конец очереди."""
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    """Берёт элемент из начала очереди и возвращает его."""
    if not q:
        raise IndexError("dequeue from empty queue")
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    """Возвращает первый элемент очереди без удаления."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q: deque) -> bool:
    """Возвращает True, если очередь пуста."""
    return not q


def is_balanced(s: str) -> bool:
    """Проверяет, правильно ли расставлены скобки (), [] и {}."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in s:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs:
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return not stack
