import heapq
import uuid

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    """Вузол бінарного дерева (структура з наданого базового коду)."""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def heap_to_tree(heap, index=0):
    """Будує дерево з масиву купи за формулами індексів (left=2i+1, right=2i+2)."""
    if index >= len(heap):
        return None

    node = Node(heap[index])
    node.left = heap_to_tree(heap, 2 * index + 1)
    node.right = heap_to_tree(heap, 2 * index + 2)

    return node


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Рекурсивно додає вузли/ребра у граф і обчислює координати вузлів."""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            left_x = x - 1 / 2 ** layer
            pos[node.left.id] = (left_x, y - 1)
            add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            right_x = x + 1 / 2 ** layer
            pos[node.right.id] = (right_x, y - 1)
            add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root, title="Бінарна купа"):
    """Візуалізує дерево купи через NetworkX і matplotlib."""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {node: data["label"] for node, data in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    plt.show()


def parse_values(args):
    if not args:
        return [1, 3, 5, 7, 9, 8]
    return [int(x) for x in args]


def main():
    import sys

    values = parse_values(sys.argv[1:])

    # heapify гарантує валідну min-купу (parent <= children) незалежно від вводу
    heap = values.copy()
    heapq.heapify(heap)

    print(f"Масив купи (min-heap): {heap}")

    tree_root = heap_to_tree(heap)
    draw_tree(tree_root, title=f"Бінарна min-купа: {heap}")


if __name__ == "__main__":
    main()
