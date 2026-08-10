"""
Завдання 3. Дерева, алгоритм Дейкстри.

Реалізовано алгоритм Дейкстри для знаходження найкоротших шляхів у зваженому
графі з використанням бінарної купи (модуль heapq) для оптимізації вибору
вершини з мінімальною поточною відстанню.
"""

import heapq
from collections import defaultdict


class Graph:
    def __init__(self):
        self.edges = defaultdict(list)  # {вершина: [(сусід, вага), ...]}

    def add_edge(self, u, v, weight):
        """Додає ребро (граф неорієнтований)."""
        self.edges[u].append((v, weight))
        self.edges[v].append((u, weight))

    def vertices(self):
        return set(self.edges.keys())


def dijkstra(graph: Graph, start):
    """
    Обчислює найкоротші шляхи від вершини start до всіх інших вершин графа,
    використовуючи бінарну купу (мінімальну) для вибору вершини з
    найменшою поточною відстанню.

    Складність: O((V + E) log V), де V — кількість вершин, E — кількість ребер.

    Повертає словник {вершина: найкоротша_відстань}.
    """
    distances = {vertex: float("inf") for vertex in graph.vertices()}
    distances[start] = 0

    visited = set()
    priority_queue = [(0, start)]  # (відстань, вершина) — бінарна купа за відстанню

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # Якщо вершину вже остаточно оброблено — пропускаємо
        # (це стандартна "лінива" оптимізація для heapq без decrease-key)
        if current_vertex in visited:
            continue
        visited.add(current_vertex)

        for neighbor, weight in graph.edges[current_vertex]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


if __name__ == "__main__":
    g = Graph()
    edges = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("B", "C", 1),
        ("B", "D", 5),
        ("C", "D", 8),
        ("C", "E", 10),
        ("D", "E", 2),
        ("D", "F", 6),
        ("E", "F", 3),
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)

    start_vertex = "A"
    shortest_paths = dijkstra(g, start_vertex)

    print(f"Найкоротші шляхи від вершини '{start_vertex}':\n")
    for vertex in sorted(shortest_paths):
        print(f"  {start_vertex} -> {vertex}: {shortest_paths[vertex]}")

    # Перевірка коректності на простому прикладі
    assert shortest_paths["A"] == 0
    assert shortest_paths["C"] == 2       # A -> C
    assert shortest_paths["B"] == 3       # A -> C -> B (2+1)
    assert shortest_paths["D"] == 8       # A -> C -> B -> D (2+1+5)
    print("\nПеревірку пройдено успішно [OK]")
