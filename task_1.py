class Node:
    def __init__(self, data=None):
        self.data = data
        # next може бути або Node, або None (для останнього вузла); значення поки None
        self.next: "Node | None" = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def print_list(self):
        current = self.head
        values = []

        while current:
            values.append(str(current.data))
            current = current.next

        print(" -> ".join(values))

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def sort(self):
        self.head = merge_sort(self.head)


def get_middle(head):
    if head is None:
        return head

    slow = head
    fast = head.next

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow


def merge_sorted_lists(left, right):
    dummy = Node()
    current = dummy

    while left is not None and right is not None:
        if left.data <= right.data:
            node = left
            left = left.next
        else:
            node = right
            right = right.next

        current.next = node
        current = node

    current.next = left if left is not None else right

    return dummy.next


def merge_sort(head):
    if head is None or head.next is None:
        return head

    middle = get_middle(head)
    next_to_middle = middle.next
    middle.next = None

    left = merge_sort(head)
    right = merge_sort(next_to_middle)

    return merge_sorted_lists(left, right)


def create_linked_list(values):
    linked_list = LinkedList()

    for value in values:
        linked_list.insert_at_end(value)

    return linked_list


def parse_values(args):
    if not args:
        return [5, 3, 8, 4, 2]
    return [int(x) for x in args]


if __name__ == "__main__":
    import sys

    values = parse_values(sys.argv[1:])

    print("Початковий список:")
    linked_list = create_linked_list(values)
    linked_list.print_list()

    print("\nРеверсований список:")
    linked_list.reverse()
    linked_list.print_list()

    print("\nВідсортований список:")
    linked_list.sort()
    linked_list.print_list()

    print("\nОб'єднання двох відсортованих списків:")
    evens = sorted(x for x in values if x % 2 == 0)
    odds = sorted(x for x in values if x % 2 != 0)
    list1 = create_linked_list(evens)
    list2 = create_linked_list(odds)
    print(f"Список 1 (парні): {evens}")
    print(f"Список 2 (непарні): {odds}")

    merged_head = merge_sorted_lists(list1.head, list2.head)

    merged_list = LinkedList()
    merged_list.head = merged_head
    merged_list.print_list()