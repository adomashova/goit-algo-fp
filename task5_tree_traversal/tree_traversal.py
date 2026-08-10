"""
Завдання 5. Візуалізація обходу бінарного дерева.

Реалізовано DFS (обхід у глибину, зі стеком) та BFS (обхід у ширину,
з чергою) БЕЗ використання рекурсії. Кожен відвіданий вузол отримує
унікальний колір у форматі #RRGGBB, що змінюється від темного до
світлого відтінку залежно від порядку відвідування.
"""

import uuid
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Дерево", save_path=None):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2000, node_color=colors)
    plt.title(title)

    if save_path:
        plt.savefig(save_path, dpi=120, bbox_inches='tight')
        plt.close()
    else:
        plt.show()


def _generate_color(step: int, total_steps: int) -> str:
    """
    Генерує колір у 16-системі RGB (#RRGGBB), що змінюється від темного
    до світлого відтінку синього залежно від порядку обходу `step`.
    """
    if total_steps <= 1:
        ratio = 1.0
    else:
        ratio = step / (total_steps - 1)

    # Темний синій (#1296F0 -> темніший варіант) до світлого (майже білого)
    start = (0x12, 0x2A, 0x40)   # темний відтінок
    end = (0xAF, 0xE0, 0xFF)     # світлий відтінок

    r = int(start[0] + (end[0] - start[0]) * ratio)
    g = int(start[1] + (end[1] - start[1]) * ratio)
    b = int(start[2] + (end[2] - start[2]) * ratio)

    return f"#{r:02X}{g:02X}{b:02X}"


def dfs_traversal_iterative(root: Node) -> list:
    """
    Обхід дерева в глибину (DFS) ітеративно, за допомогою стека (list, LIFO).
    Повертає список відвіданих вузлів у порядку обходу.
    """
    if root is None:
        return []

    visited_order = []
    stack = [root]

    while stack:
        node = stack.pop()  # стек: беремо останній доданий елемент
        visited_order.append(node)

        # Спочатку кладемо правого нащадка, щоб лівий обробився першим
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return visited_order


def bfs_traversal_iterative(root: Node) -> list:
    """
    Обхід дерева в ширину (BFS) ітеративно, за допомогою черги
    (collections.deque, FIFO).
    Повертає список відвіданих вузлів у порядку обходу.
    """
    if root is None:
        return []

    visited_order = []
    queue = deque([root])

    while queue:
        node = queue.popleft()  # черга: беремо перший доданий елемент
        visited_order.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return visited_order


def visualize_traversal(root: Node, order: list, title: str, save_path: str):
    """Присвоює кожному вузлу колір відповідно до порядку обходу і візуалізує."""
    total = len(order)
    for step, node in enumerate(order):
        node.color = _generate_color(step, total)

    draw_tree(root, title=title, save_path=save_path)


def build_sample_tree() -> Node:
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


if __name__ == "__main__":
    # --- DFS ---
    tree_dfs = build_sample_tree()
    dfs_order = dfs_traversal_iterative(tree_dfs)
    print("Порядок обходу DFS (стек):", [n.val for n in dfs_order])
    visualize_traversal(
        tree_dfs, dfs_order,
        title="Обхід у глибину (DFS, стек)",
        save_path="dfs_traversal.png"
    )

    # --- BFS ---
    tree_bfs = build_sample_tree()
    bfs_order = bfs_traversal_iterative(tree_bfs)
    print("Порядок обходу BFS (черга):", [n.val for n in bfs_order])
    visualize_traversal(
        tree_bfs, bfs_order,
        title="Обхід у ширину (BFS, черга)",
        save_path="bfs_traversal.png"
    )

    print("\nЗбережено: dfs_traversal.png, bfs_traversal.png")
