import uuid
import heapq
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    """Клас для представлення вузла бінарного дерева"""
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Додатковий аргумент для зберігання кольору вузла
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає ребра та вузли до графа для візуалізації дерева.
    
    Args:
        graph: NetworkX граф
        node: Поточний вузол дерева
        pos: Словник позицій вузлів
        x, y: Координати поточного вузла
        layer: Рівень глибини дерева
    
    Returns:
        Оновлений граф
    """
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Бінарне дерево"):
    """
    Візуалізує бінарне дерево.
    
    Args:
        tree_root: Корінь дерева
        title: Заголовок графіка
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 7))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=2500, node_color=colors, font_size=16, font_weight='bold')
    plt.title(title, fontsize=16, fontweight='bold')
    plt.show()


def heap_to_tree(heap_array, index=0):
    """
    Перетворює масив (бінарну купу) в структуру бінарного дерева.
    
    Args:
        heap_array: Список, що представляє бінарну купу
        index: Поточний індекс елемента в масиві
    
    Returns:
        Корінь побудованого дерева або None
    """
    if index >= len(heap_array):
        return None
    
    # Створюємо вузол з поточного елемента
    node = Node(heap_array[index])
    
    # Індекси лівого та правого дочірніх елементів
    left_index = 2 * index + 1
    right_index = 2 * index + 2
    
    # Рекурсивно будуємо ліве та праве піддерево
    node.left = heap_to_tree(heap_array, left_index)
    node.right = heap_to_tree(heap_array, right_index)
    
    return node


def visualize_heap(heap_array, heap_type="min"):
    """
    Візуалізує бінарну купу.
    
    Args:
        heap_array: Список, що представляє бінарну купу
        heap_type: Тип купи ("min" або "max")
    """
    if not heap_array:
        print("Купа порожня!")
        return
    
    # Перетворюємо купу в дерево
    tree_root = heap_to_tree(heap_array)
    
    # Візуалізуємо дерево
    title = f"Візуалізація бінарної {'мін-' if heap_type == 'min' else 'макс-'}купи"
    draw_tree(tree_root, title)


def build_min_heap(elements):
    """
    Будує мінімальну купу з списку елементів.
    
    Args:
        elements: Список елементів
    
    Returns:
        Список у вигляді мінімальної купи
    """
    heap = elements.copy()
    heapq.heapify(heap)
    return heap


def build_max_heap(elements):
    """
    Будує максимальну купу з списку елементів.
    
    Args:
        elements: Список елементів
    
    Returns:
        Список у вигляді максимальної купи
    """
    # Для максимальної купи інвертуємо знаки
    heap = [-x for x in elements]
    heapq.heapify(heap)
    # Повертаємо позитивні значення
    return [-x for x in heap]


def main():
    """Головна функція програми"""
    print("="*70)
    print("Візуалізація бінарної купи (піраміди)")
    print("="*70)
    
    # Приклад: Мінімальна купа
    print("\n📊 Мінімальна бінарна купа")
    print("-"*70)
    heap = [0, 4, 1, 5, 10, 3]
    print(f"Купа (масив): {heap}")
    print("\nСтруктура дерева:")
    print("       0")
    print("      / \\")
    print("     4   1")
    print("    / \\  /")
    print("   5  10 3")
    print("-"*70)
    
    visualize_heap(heap, "min")
    
    print("\n" + "="*70)
    print("✅ Візуалізація бінарної купи завершена!")
    print("="*70)


if __name__ == "__main__":
    main()
