import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """Клас для представлення вузла бінарного дерева"""
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає ребра та вузли до графа для візуалізації дерева.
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


def draw_tree(tree_root, title="Бінарне дерево", ax=None):
    """
    Візуалізує бінарне дерево з кольорами вузлів.
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    if ax is None:
        plt.figure(figsize=(12, 8))
        ax = plt.gca()
    
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=2500, node_color=colors, font_size=14, font_weight='bold',
            edge_color='gray', width=2, ax=ax)
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15)
    ax.axis('off')


def generate_color(step, total_steps):
    """
    Генерує колір від темного до світлого відтінку залежно від кроку обходу.
    
    Args:
        step: Поточний крок (0-based)
        total_steps: Загальна кількість кроків
    
    Returns:
        Колір у форматі hex (#RRGGBB)
    """
    # Від темного синього до світло-блакитного
    # Початковий колір: темний (#1a1a4d)
    # Кінцевий колір: світлий (#87CEEB)
    
    ratio = step / max(total_steps - 1, 1)
    
    # RGB для темного синього
    start_r, start_g, start_b = 26, 26, 77
    # RGB для світло-блакитного
    end_r, end_g, end_b = 135, 206, 235
    
    # Інтерполяція кольорів
    r = int(start_r + (end_r - start_r) * ratio)
    g = int(start_g + (end_g - start_g) * ratio)
    b = int(start_b + (end_b - start_b) * ratio)
    
    return f'#{r:02x}{g:02x}{b:02x}'


def dfs_traversal(root):
    """
    Обхід дерева в глибину (DFS) з використанням стека.
    НЕ використовує рекурсію!
    
    Args:
        root: Корінь дерева
    
    Returns:
        Список вузлів у порядку обходу DFS
    """
    if root is None:
        return []
    
    visited_order = []
    stack = [root]  # Використовуємо список як стек
    visited = set()
    
    while stack:
        # Витягуємо вузол зі стека (LIFO - Last In First Out)
        node = stack.pop()
        
        if node.id not in visited:
            visited.add(node.id)
            visited_order.append(node)
            
            # Додаємо дочірні вузли до стека
            # Спочатку правий, потім лівий, щоб лівий оброблявся першим
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    
    return visited_order


def bfs_traversal(root):
    """
    Обхід дерева в ширину (BFS) з використанням черги.
    НЕ використовує рекурсію!
    
    Args:
        root: Корінь дерева
    
    Returns:
        Список вузлів у порядку обходу BFS
    """
    if root is None:
        return []
    
    visited_order = []
    queue = deque([root])  # Використовуємо deque як чергу
    
    while queue:
        # Витягуємо вузол з черги (FIFO - First In First Out)
        node = queue.popleft()
        visited_order.append(node)
        
        # Додаємо дочірні вузли до черги
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return visited_order


def visualize_both_traversals(root):
    """
    Візуалізує обидва обходи дерева (DFS і BFS) на одному зображенні.
    """
    # Створюємо фігуру з двома підграфіками
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # DFS обхід
    print("\n" + "="*70)
    print("Обхід дерева в глибину (DFS) з використанням стека")
    print("="*70)
    
    visited_order_dfs = dfs_traversal(root)
    total_nodes = len(visited_order_dfs)
    
    for step, node in enumerate(visited_order_dfs):
        node.color = generate_color(step, total_nodes)
    
    print(f"\nПорядок обходу DFS: {' → '.join(str(node.val) for node in visited_order_dfs)}")
    print("Кольори: від темного (перший вузол) до світлого (останній вузол)")
    
    draw_tree(root, "DFS (обхід в глибину) - використання стека", ax=ax1)
    
    # BFS обхід - створюємо нове дерево
    root_bfs = create_sample_tree()
    
    print("\n" + "="*70)
    print("Обхід дерева в ширину (BFS) з використанням черги")
    print("="*70)
    
    visited_order_bfs = bfs_traversal(root_bfs)
    
    for step, node in enumerate(visited_order_bfs):
        node.color = generate_color(step, total_nodes)
    
    print(f"\nПорядок обходу BFS: {' → '.join(str(node.val) for node in visited_order_bfs)}")
    print("Кольори: від темного (перший вузол) до світлого (останній вузол)")
    print("="*70)
    
    draw_tree(root_bfs, "BFS (обхід в ширину) - використання черги", ax=ax2)
    
    plt.suptitle("Порівняння обходів бінарного дерева", 
                 fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.show()


def create_sample_tree():
    """
    Створює приклад бінарного дерева для демонстрації.
    """
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    
    return root


def main():
    """Головна функція програми"""
    print("="*70)
    print("Візуалізація обходу бінарного дерева")
    print("="*70)
    print("\nСтруктура дерева:")
    print("       0")
    print("      / \\")
    print("     4   1")
    print("    / \\  /")
    print("   5  10 3")
    print("="*70)
    
    # Створюємо дерево
    tree = create_sample_tree()
    
    # Візуалізація обох обходів на одному зображенні
    visualize_both_traversals(tree)
    
    print("\n" + "="*70)
    print("✅ Візуалізація обходів дерева завершена!")
    print("="*70)
    print("\n📚 Пояснення:")
    print("-"*70)
    print("DFS (Depth-First Search) - обхід в глибину:")
    print("  • Використовує СТЕК (LIFO - Last In, First Out)")
    print("  • Йде максимально глибоко по одній гілці")
    print("  • Порядок: корінь → ліва гілка → права гілка")
    print()
    print("BFS (Breadth-First Search) - обхід в ширину:")
    print("  • Використовує ЧЕРГУ (FIFO - First In, First Out)")
    print("  • Обробляє вузли рівень за рівнем")
    print("  • Порядок: рівень 0 → рівень 1 → рівень 2 → ...")
    print()
    print("Градієнт кольорів показує порядок відвідування вузлів:")
    print("  • Темні відтінки (#1a1a4d) - перші вузли")
    print("  • Світлі відтінки (#87CEEB) - останні вузли")
    print("="*70)
    print()
    print("Градієнт кольорів показує порядок відвідування вузлів:")
    print("  • Темні відтінки (#1a1a4d) - перші вузли")
    print("  • Світлі відтінки (#87CEEB) - останні вузли")
    print("="*70)


if __name__ == "__main__":
    main()
