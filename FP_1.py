class Node:
    """Клас для представлення вузла однозв'язного списку"""
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    """Клас для представлення однозв'язного списку"""
    def __init__(self):
        self.head = None
    
    def insert_at_beginning(self, data):
        """Вставка елемента на початок списку"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def insert_at_end(self, data):
        """Вставка елемента в кінець списку"""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def print_list(self):
        """Виведення списку"""
        if self.head is None:
            print("Список порожній")
            return
        
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))
    
    def to_list(self):
        """Перетворення однозв'язного списку в Python list"""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result


def reverse_linked_list(linked_list):
    """
    Функція для реверсування однозв'язного списку.
    Змінює посилання між вузлами.
    
    Args:
        linked_list: Об'єкт LinkedList для реверсування
    """
    prev = None
    current = linked_list.head
    
    while current is not None:
        next_node = current.next  # Зберігаємо посилання на наступний вузол
        current.next = prev        # Змінюємо напрямок посилання
        prev = current            # Переміщуємо prev вперед
        current = next_node       # Переміщуємо current вперед
    
    linked_list.head = prev  # Оновлюємо голову списку


def merge_sort_linked_list(linked_list):
    """
    Функція для сортування однозв'язного списку методом злиття (merge sort).
    
    Args:
        linked_list: Об'єкт LinkedList для сортування
    """
    if linked_list.head is None:
        return
    
    linked_list.head = _merge_sort_recursive(linked_list.head)


def _merge_sort_recursive(head):
    """
    Рекурсивна функція для сортування злиттям.
    
    Args:
        head: Голова списку або підсписку
    
    Returns:
        Голова відсортованого списку
    """
    # Базовий випадок: якщо список порожній або має один елемент
    if head is None or head.next is None:
        return head
    
    # Розділяємо список на дві половини
    middle = _get_middle(head)
    next_to_middle = middle.next
    middle.next = None
    
    # Рекурсивно сортуємо обидві половини
    left = _merge_sort_recursive(head)
    right = _merge_sort_recursive(next_to_middle)
    
    # Об'єднуємо відсортовані половини
    sorted_list = _merge_two_sorted_lists(left, right)
    
    return sorted_list


def _get_middle(head):
    """
    Знаходить середній елемент списку використовуючи техніку двох вказівників.
    
    Args:
        head: Голова списку
    
    Returns:
        Вузол, що знаходиться в середині списку
    """
    if head is None:
        return head
    
    slow = head
    fast = head
    
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    
    return slow


def _merge_two_sorted_lists(left, right):
    """
    Допоміжна функція для об'єднання двох відсортованих списків.
    
    Args:
        left: Голова першого відсортованого списку
        right: Голова другого відсортованого списку
    
    Returns:
        Голова об'єднаного відсортованого списку
    """
    if left is None:
        return right
    if right is None:
        return left
    
    # Вибираємо менший елемент як голову результату
    if left.data <= right.data:
        result = left
        result.next = _merge_two_sorted_lists(left.next, right)
    else:
        result = right
        result.next = _merge_two_sorted_lists(left, right.next)
    
    return result


def merge_two_sorted_linked_lists(list1, list2):
    """
    Функція для об'єднання двох відсортованих однозв'язних списків в один відсортований список.
    
    Args:
        list1: Перший відсортований LinkedList
        list2: Другий відсортований LinkedList
    
    Returns:
        Новий LinkedList, що містить всі елементи з обох списків у відсортованому порядку
    """
    merged_list = LinkedList()
    merged_list.head = _merge_two_sorted_lists(list1.head, list2.head)
    return merged_list


# Демонстрація роботи функцій
if __name__ == "__main__":
    print("=" * 60)
    print("Демонстрація роботи з однозв'язним списком")
    print("=" * 60)
    
    # Тест 1: Реверсування списку
    print("\n1. РЕВЕРСУВАННЯ СПИСКУ")
    print("-" * 60)
    llist1 = LinkedList()
    llist1.insert_at_end(1)
    llist1.insert_at_end(2)
    llist1.insert_at_end(3)
    llist1.insert_at_end(4)
    llist1.insert_at_end(5)
    
    print("Оригінальний список:")
    llist1.print_list()
    
    reverse_linked_list(llist1)
    print("Реверсований список:")
    llist1.print_list()
    
    # Тест 2: Сортування списку
    print("\n2. СОРТУВАННЯ СПИСКУ")
    print("-" * 60)
    llist2 = LinkedList()
    llist2.insert_at_end(64)
    llist2.insert_at_end(34)
    llist2.insert_at_end(25)
    llist2.insert_at_end(12)
    llist2.insert_at_end(22)
    llist2.insert_at_end(11)
    llist2.insert_at_end(90)
    
    print("Невідсортований список:")
    llist2.print_list()
    
    merge_sort_linked_list(llist2)
    print("Відсортований список (merge sort):")
    llist2.print_list()
    
    # Тест 3: Об'єднання двох відсортованих списків
    print("\n3. ОБ'ЄДНАННЯ ДВОХ ВІДСОРТОВАНИХ СПИСКІВ")
    print("-" * 60)
    
    # Створюємо перший відсортований список
    sorted_list1 = LinkedList()
    sorted_list1.insert_at_end(1)
    sorted_list1.insert_at_end(3)
    sorted_list1.insert_at_end(5)
    sorted_list1.insert_at_end(7)
    
    print("Перший відсортований список:")
    sorted_list1.print_list()
    
    # Створюємо другий відсортований список
    sorted_list2 = LinkedList()
    sorted_list2.insert_at_end(2)
    sorted_list2.insert_at_end(4)
    sorted_list2.insert_at_end(6)
    sorted_list2.insert_at_end(8)
    
    print("Другий відсортований список:")
    sorted_list2.print_list()
    
    # Об'єднуємо списки
    merged_list = merge_two_sorted_linked_lists(sorted_list1, sorted_list2)
    print("Об'єднаний відсортований список:")
    merged_list.print_list()
    
    # Додатковий тест: об'єднання списків різної довжини
    print("\n4. ДОДАТКОВИЙ ТЕСТ: Об'єднання списків різної довжини")
    print("-" * 60)
    
    list_a = LinkedList()
    list_a.insert_at_end(10)
    list_a.insert_at_end(20)
    list_a.insert_at_end(30)
    
    list_b = LinkedList()
    list_b.insert_at_end(5)
    list_b.insert_at_end(15)
    list_b.insert_at_end(25)
    list_b.insert_at_end(35)
    list_b.insert_at_end(45)
    
    print("Список A:")
    list_a.print_list()
    print("Список B:")
    list_b.print_list()
    
    merged = merge_two_sorted_linked_lists(list_a, list_b)
    print("Об'єднаний список:")
    merged.print_list()
    
    print("\n" + "=" * 60)
    print("Всі тести успішно завершено!")
    print("=" * 60)
