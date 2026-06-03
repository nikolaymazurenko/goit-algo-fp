import heapq

import matplotlib.pyplot as plt
import networkx as nx


# Зважений неорієнтований граф: список ребер (вершина1, вершина2, вага)
EDGES = [
    ("A", "B", 5),
    ("A", "C", 10),
    ("B", "D", 3),
    ("C", "D", 2),
    ("D", "E", 4),
    ("D", "F", 8),
    ("E", "F", 6),
    ("E", "G", 5),
    ("F", "G", 2),
]


def build_adjacency(edges):
    """Будує словник суміжності {вершина: {сусід: вага}} для неорієнтованого графа."""
    graph = {}

    for u, v, weight in edges:
        graph.setdefault(u, {})[v] = weight
        graph.setdefault(v, {})[u] = weight

    return graph


def dijkstra(graph, start):
    """Алгоритм Дейкстри на бінарній купі. Повертає (distances, previous)."""
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    previous = {vertex: None for vertex in graph}
    visited = set()

    heap = [(0, start)]  # бінарна купа пар (відстань, вершина)

    while heap:
        current_distance, current = heapq.heappop(heap)

        if current in visited:
            continue
        visited.add(current)

        for neighbor, weight in graph[current].items():
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heapq.heappush(heap, (new_distance, neighbor))

    return distances, previous


def reconstruct_path(previous, start, target):
    """Відновлює найкоротший шлях від start до target за словником попередників."""
    path = []
    node = target

    while node is not None:
        path.append(node)
        node = previous[node]

    path.reverse()

    return path if path and path[0] == start else []


def print_results(distances, previous, start):
    """Виводить найкоротші відстані та маршрути від стартової вершини."""
    print(f"Найкоротші шляхи від вершини '{start}':\n")

    for vertex in sorted(distances):
        distance = distances[vertex]
        path = reconstruct_path(previous, start, vertex)
        path_str = " -> ".join(path) if path else "-"
        print(f"  {vertex}: відстань = {distance:<3} шлях: {path_str}")


def visualize_graph(edges, start):
    """Візуалізує зважений граф через NetworkX і matplotlib."""
    G = nx.Graph()

    for u, v, weight in edges:
        G.add_edge(u, v, weight=weight)

    pos = nx.spring_layout(G, seed=42)

    node_colors = ["salmon" if node == start else "skyblue" for node in G.nodes()]

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=node_colors,
        node_size=700,
        font_weight="bold",
    )

    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    plt.title(f"Зважений граф (стартова вершина: {start})")
    plt.show()


def main():
    start = "A"

    graph = build_adjacency(EDGES)
    distances, previous = dijkstra(graph, start)

    print_results(distances, previous, start)

    visualize_graph(EDGES, start)


if __name__ == "__main__":
    main()
