"""
Завдання 1. Структури даних. Сортування. Робота з однозв'язним списком.

Реалізовано:
1. reverse_list      — реверсування однозв'язного списку (зміна посилань).
2. sort_linked_list   — сортування списку злиттям (merge sort), O(n log n).
3. merge_two_sorted_lists — злиття двох відсортованих списків в один.
"""


class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next
        return result

    def from_list(self, values):
        for v in values:
            self.insert_at_end(v)
        return self

    def __repr__(self):
        return " -> ".join(str(v) for v in self.to_list())


def reverse_list(llist: LinkedList) -> LinkedList:
    """
    Реверсує однозв'язний список, змінюючи посилання між вузлами
    (без створення нових вузлів). Складність: O(n) за часом, O(1) за пам'яттю.
    """
    prev = None
    current = llist.head

    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    llist.head = prev
    return llist


def _split_middle(head: Node):
    """Розбиває список навпіл за допомогою методу двох вказівників."""
    if head is None or head.next is None:
        return head, None

    slow, fast = head, head.next
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    mid = slow.next
    slow.next = None
    return head, mid


def _merge_nodes(a: Node, b: Node) -> Node:
    """Зливає два відсортовані ланцюжки вузлів в один відсортований."""
    dummy = Node()
    tail = dummy

    while a is not None and b is not None:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    tail.next = a if a is not None else b
    return dummy.next


def _merge_sort(head: Node) -> Node:
    if head is None or head.next is None:
        return head

    left, right = _split_middle(head)
    left_sorted = _merge_sort(left)
    right_sorted = _merge_sort(right)
    return _merge_nodes(left_sorted, right_sorted)


def sort_linked_list(llist: LinkedList) -> LinkedList:
    """
    Сортує однозв'язний список алгоритмом сортування злиттям (merge sort).
    Складність: O(n log n) за часом, O(log n) за пам'яттю (стек рекурсії).
    """
    llist.head = _merge_sort(llist.head)
    return llist


def merge_two_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    """
    Об'єднує два ВІДСОРТОВАНІ однозв'язні списки в один відсортований список.
    Складність: O(n + m).
    """
    merged_head = _merge_nodes(list1.head, list2.head)
    result = LinkedList()
    result.head = merged_head
    return result


if __name__ == "__main__":
    print("=== Реверсування списку ===")
    llist = LinkedList().from_list([1, 2, 3, 4, 5])
    print("До:   ", llist)
    reverse_list(llist)
    print("Після:", llist)

    print("\n=== Сортування списку (merge sort) ===")
    llist2 = LinkedList().from_list([5, 3, 8, 1, 9, 2, 7])
    print("До:   ", llist2)
    sort_linked_list(llist2)
    print("Після:", llist2)

    print("\n=== Злиття двох відсортованих списків ===")
    sorted1 = LinkedList().from_list([1, 3, 5, 7])
    sorted2 = LinkedList().from_list([2, 4, 6, 8, 10])
    print("Список 1:", sorted1)
    print("Список 2:", sorted2)
    merged = merge_two_sorted_lists(sorted1, sorted2)
    print("Результат:", merged)

    # Перевірка коректності
    assert llist.to_list() == [5, 4, 3, 2, 1]
    assert llist2.to_list() == [1, 2, 3, 5, 7, 8, 9]
    assert merged.to_list() == sorted([1, 3, 5, 7, 2, 4, 6, 8, 10])
    print("\nВсі перевірки пройдено успішно [OK]")
