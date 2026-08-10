"""
Завдання 4. Візуалізація піраміди (бінарної купи).

Використовуємо базовий код з методички (клас Node, функції add_edges та
draw_tree) і будуємо на його основі функцію, яка перетворює масив бінарної
купи на бінарне дерево та візуалізує його.
"""

import uuid
import heapq

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color            # Колір вузла (для відображення)
        self.id = str(uuid.uuid4())   # Унікальний ідентифікатор вузла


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


def draw_tree(tree_root, title="Візуалізація дерева", save_path=None):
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


def build_heap_tree(heap_array: list) -> Node:
    """
    Перетворює масив бінарної купи (у якому для елемента з індексом i
    діти знаходяться на індексах 2*i+1 та 2*i+2) на дерево з об'єктів Node,
    щоб потім його можна було візуалізувати функцією draw_tree.
    """
    if not heap_array:
        return None

    nodes = [Node(value) for value in heap_array]

    for i, node in enumerate(nodes):
        left_index = 2 * i + 1
        right_index = 2 * i + 2
        if left_index < len(nodes):
            node.left = nodes[left_index]
        if right_index < len(nodes):
            node.right = nodes[right_index]

    return nodes[0]


def visualize_heap(heap_array: list, title="Бінарна купа", save_path=None):
    """
    Приймає масив (список), що представляє бінарну купу, будує з нього
    дерево та візуалізує його.
    """
    root = build_heap_tree(heap_array)
    if root is None:
        print("Купа порожня, немає що візуалізувати.")
        return
    draw_tree(root, title=title, save_path=save_path)


if __name__ == "__main__":
    # Довільний масив, з якого будуємо мін-купу за допомогою heapq
    data = [9, 4, 17, 1, 8, 15, 6, 20, 3]

    heap_array = data.copy()
    heapq.heapify(heap_array)  # перетворюємо на бінарну (мін-)купу

    print("Вихідний масив:", data)
    print("Масив після heapify (мін-купа):", heap_array)

    visualize_heap(
        heap_array,
        title="Візуалізація бінарної (мін-)купи",
        save_path="heap_visualization.png"
    )
    print("Збережено зображення: heap_visualization.png")
