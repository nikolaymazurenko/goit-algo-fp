from collections import deque

import matplotlib.pyplot as plt
import networkx as nx

# Перевикористовуємо код побудови дерева із Завдання 4
from task_4 import Node, heap_to_tree, add_edges


def generate_colors(n):
    """n кольорів градієнтом від темного до світлого (hex RGB) за порядком обходу."""
    start = (8, 48, 107)     # темно-синій (перший відвіданий)
    end = (198, 219, 239)    # світло-синій (останній відвіданий)

    colors = []
    for i in range(n):
        t = i / (n - 1) if n > 1 else 0
        r = round(start[0] + (end[0] - start[0]) * t)
        g = round(start[1] + (end[1] - start[1]) * t)
        b = round(start[2] + (end[2] - start[2]) * t)
        colors.append(f"#{r:02X}{g:02X}{b:02X}")

    return colors


def dfs_traverse(root):
    """Обхід у глибину через СТЕК (без рекурсії). Повертає вузли в порядку відвідування."""
    visited = []
    stack = [root]

    while stack:
        node = stack.pop()
        if node is None:
            continue

        visited.append(node)
        # праву кладемо першою, щоб ліва оброблялась раніше (LIFO)
        stack.append(node.right)
        stack.append(node.left)

    return visited


def bfs_traverse(root):
    """Обхід у ширину через ЧЕРГУ (без рекурсії). Повертає вузли в порядку відвідування."""
    visited = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node is None:
            continue

        visited.append(node)
        queue.append(node.left)
        queue.append(node.right)

    return visited


def apply_colors(order):
    """Призначає вузлам кольори згідно з порядком їх відвідування."""
    colors = generate_colors(len(order))
    for node, color in zip(order, colors):
        node.color = color


def draw_traversal(root, title):
    """Малює дерево з уже призначеними кольорами вузлів (на основі add_edges із Завдання 4)."""
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = add_edges(tree, root, pos)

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


def parse_values(args):
    if not args:
        return [0, 4, 1, 5, 10, 3]
    return [int(x) for x in args]


def main():
    import sys

    values = parse_values(sys.argv[1:])
    root = heap_to_tree(values)

    dfs_order = dfs_traverse(root)
    apply_colors(dfs_order)
    print("DFS (стек):", [node.val for node in dfs_order])
    draw_traversal(root, "Обхід у глибину (DFS) — стек")

    bfs_order = bfs_traverse(root)
    apply_colors(bfs_order)
    print("BFS (черга):", [node.val for node in bfs_order])
    draw_traversal(root, "Обхід у ширину (BFS) — черга")

    plt.show()


if __name__ == "__main__":
    main()
