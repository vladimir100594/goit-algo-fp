import heapq
import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict


class Graph:
    """Клас для представлення зваженого графа"""
    
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v, weight):
        """
        Додає зважене ребро до графа (неорієнтоване).
        
        Args:
            u: Початкова вершина
            v: Кінцева вершина
            weight: Вага ребра
        """
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def add_directed_edge(self, u, v, weight):
        """
        Додає зважене орієнтоване ребро до графа.
        
        Args:
            u: Початкова вершина
            v: Кінцева вершина
            weight: Вага ребра
        """
        self.graph[u].append((v, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def get_vertices(self):
        """Повертає множину всіх вершин графа"""
        return self.vertices
    
    def get_neighbors(self, vertex):
        """Повертає сусідів вершини з вагами ребер"""
        return self.graph[vertex]


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів від початкової вершини
    до всіх інших вершин графа, використовуючи бінарну купу (heapq).
    
    Args:
        graph: Об'єкт Graph
        start: Початкова вершина
    
    Returns:
        distances: Словник з найкоротшими відстанями до кожної вершини
        previous: Словник для відновлення шляхів
    """
    # Ініціалізація відстаней та попередніх вершин
    distances = {vertex: float('infinity') for vertex in graph.get_vertices()}
    distances[start] = 0
    previous = {vertex: None for vertex in graph.get_vertices()}
    
    # Бінарна купа (пріоритетна черга): (відстань, вершина)
    priority_queue = [(0, start)]
    
    # Множина відвіданих вершин
    visited = set()
    
    while priority_queue:
        # Вибираємо вершину з найменшою відстанню (використовуємо бінарну купу)
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        # Якщо вершина вже відвідана, пропускаємо
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        # Якщо поточна відстань більша за збережену, пропускаємо
        if current_distance > distances[current_vertex]:
            continue
        
        # Перевіряємо всіх сусідів поточної вершини
        for neighbor, weight in graph.get_neighbors(current_vertex):
            distance = current_distance + weight
            
            # Якщо знайшли коротший шлях до сусіда
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                # Додаємо сусіда до купи з новою відстанню
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances, previous


def get_shortest_path(previous, start, end):
    """
    Відновлює найкоротший шлях від початкової до кінцевої вершини.
    
    Args:
        previous: Словник попередніх вершин з алгоритму Дейкстри
        start: Початкова вершина
        end: Кінцева вершина
    
    Returns:
        Список вершин, що утворюють найкоротший шлях
    """
    path = []
    current = end
    
    # Якщо немає шляху до кінцевої вершини
    if previous[current] is None and current != start:
        return None
    
    # Відновлюємо шлях у зворотному порядку
    while current is not None:
        path.append(current)
        current = previous[current]
    
    # Повертаємо шлях у прямому порядку
    return path[::-1]


def visualize_graph(graph, distances, previous, start):
    """
    Візуалізує граф з найкоротшими шляхами від початкової вершини.
    
    Args:
        graph: Об'єкт Graph
        distances: Словник з відстанями
        previous: Словник попередніх вершин
        start: Початкова вершина
    """
    # Створюємо NetworkX граф для візуалізації
    G = nx.Graph()
    
    # Додаємо ребра з вагами
    for vertex in graph.get_vertices():
        for neighbor, weight in graph.get_neighbors(vertex):
            G.add_edge(vertex, neighbor, weight=weight)
    
    # Налаштування відображення
    plt.figure(figsize=(14, 10))
    pos = nx.spring_layout(G, seed=42, k=2)
    
    # Малюємо всі ребра сірим кольором
    nx.draw_networkx_edges(G, pos, edge_color='lightgray', width=2, alpha=0.6)
    
    # Виділяємо ребра найкоротших шляхів
    shortest_path_edges = []
    for vertex in graph.get_vertices():
        if previous[vertex] is not None:
            shortest_path_edges.append((previous[vertex], vertex))
    
    nx.draw_networkx_edges(G, pos, edgelist=shortest_path_edges, 
                          edge_color='red', width=3, alpha=0.8)
    
    # Малюємо вершини
    node_colors = []
    for node in G.nodes():
        if node == start:
            node_colors.append('lightgreen')
        elif distances[node] == float('infinity'):
            node_colors.append('lightgray')
        else:
            node_colors.append('lightblue')
    
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1500, alpha=0.9)
    
    # Підписи вершин
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    
    # Ваги ребер
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=10)
    
    # Додаємо інформацію про відстані
    distance_labels = {}
    for node in G.nodes():
        if distances[node] == float('infinity'):
            distance_labels[node] = f"{node}\n(∞)"
        else:
            distance_labels[node] = f"{node}\n(d={distances[node]})"
    
    # Позиції для міток відстаней
    label_pos = {k: (v[0], v[1] - 0.1) for k, v in pos.items()}
    
    for node, (x, y) in label_pos.items():
        if distances[node] == float('infinity'):
            plt.text(x, y, f"d=∞", fontsize=9, ha='center', 
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
        else:
            plt.text(x, y, f"d={distances[node]}", fontsize=9, ha='center',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
    
    plt.title(f"Алгоритм Дейкстри: Найкоротші шляхи від вершини '{start}'\n"
              f"Червоні ребра - найкоротші шляхи, Зелена вершина - початкова",
              fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def print_results(distances, previous, start):
    """
    Виводить результати алгоритму Дейкстри в консоль.
    
    Args:
        distances: Словник з відстанями
        previous: Словник попередніх вершин
        start: Початкова вершина
    """
    print(f"\n{'='*70}")
    print(f"Найкоротші шляхи від вершини '{start}':")
    print(f"{'='*70}")
    
    # Сортуємо вершини для красивого виводу
    sorted_vertices = sorted(distances.keys())
    
    for vertex in sorted_vertices:
        if vertex == start:
            continue
        
        distance = distances[vertex]
        if distance == float('infinity'):
            print(f"\nВершина {vertex}: недосяжна")
        else:
            path = get_shortest_path(previous, start, vertex)
            path_str = " → ".join(path)
            print(f"\nВершина {vertex}:")
            print(f"  Відстань: {distance}")
            print(f"  Шлях: {path_str}")


def main():
    """Головна функція програми"""
    print("="*70)
    print("Алгоритм Дейкстри з використанням бінарної купи")
    print("="*70)
    
    # Створюємо граф
    graph = Graph()
    
    print("\n📊 Граф міст з найкоротшими шляхами")
    print("-"*70)
    
    # Додаємо ребра (міста та відстані між ними)
    graph.add_edge('A', 'B', 4)
    graph.add_edge('A', 'C', 2)
    graph.add_edge('B', 'C', 1)
    graph.add_edge('B', 'D', 5)
    graph.add_edge('C', 'D', 8)
    graph.add_edge('C', 'E', 10)
    graph.add_edge('D', 'E', 2)
    graph.add_edge('D', 'F', 6)
    graph.add_edge('E', 'F', 3)
    
    # Запускаємо алгоритм Дейкстри
    start_vertex = 'A'
    distances, previous = dijkstra(graph, start_vertex)
    
    # Виводимо результати
    print_results(distances, previous, start_vertex)
    
    # Візуалізуємо граф
    print(f"\n{'='*70}")
    print("Створюємо візуалізацію графа...")
    print(f"{'='*70}")
    visualize_graph(graph, distances, previous, start_vertex)
    
    print(f"\n{'='*70}")
    print("✅ Алгоритм Дейкстри успішно виконано!")
    print(f"{'='*70}")


if __name__ == "__main__":
    main()
