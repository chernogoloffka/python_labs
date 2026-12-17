from __future__ import annotations
from typing import Any, Iterable


class Node:
    """Узел односвязного списка."""

    def __init__(self, value: Any, next: Node | None = None):
        self.value = value
        self.next = next


def ll_from_list(values: Iterable[Any]) -> Node | None:
    """Собирает связный список из обычного итерируемого объекта."""
    head = None
    for value in values:
        head = ll_prepend(head, value)
    return ll_reverse(head)


def ll_to_list(head: Node | None) -> list[Any]:
    """Возвращает значения узлов от головы к хвосту."""
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def ll_length(head: Node | None) -> int:
    """Возвращает количество узлов в списке."""
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    return length


def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавляет элемент в начало списка за O(1)."""
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавляет элемент в конец списка."""
    new_node = Node(value)
    if head is None:
        return new_node

    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставляет элемент по индексу idx. Допустимы idx от 0 до ll_length(head)."""
    if idx < 0:
        raise IndexError("negative index is not supported")

    if idx == 0:
        return ll_prepend(head, value)

    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError("index out of range")
        current = current.next

    if current is None:
        raise IndexError("index out of range")

    current.next = Node(value, current.next)
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удаляет первое вхождение value. Если значение не найдено — ValueError."""
    if head is None:
        raise ValueError(f"value {value!r} not in list")

    if head.value == value:
        return head.next

    current = head
    while current.next is not None:
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next

    raise ValueError(f"value {value!r} not in list")


def ll_remove_at(head: Node | None, idx: int) -> Node | None:
    """Удаляет элемент по индексу idx."""
    if idx < 0:
        raise IndexError("negative index is not supported")

    if head is None:
        raise IndexError("index out of range")

    if idx == 0:
        return head.next

    current = head
    for _ in range(idx - 1):
        if current.next is None:
            raise IndexError("index out of range")
        current = current.next

    if current.next is None:
        raise IndexError("index out of range")

    current.next = current.next.next
    return head


def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает список на месте, не копируя значения в list."""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    """Возвращает строковое представление списка."""
    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    if not parts:
        return "None"
    return " -> ".join(parts) + " -> None"
