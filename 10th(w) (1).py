import math
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 8))
graph = {
    "1": [("2", "g"), ("3", "a"), ("4", "c")],
    "5": [("2", "b"), ("3", "d")],
    "4": [("3", "f")],
    "2": [("3", "e")],
}

pos = {
    "1": (0.0, 4.0),
    "5": (-3.0, 2.0),
    "2": (3.0, 2.0),
    "4": (-1.5, -1.0),
    "3": (1.5, -1.0),
}


def find_hamiltonian_circuit(nodes, pos):
    n = len(nodes)

    def has_edge(u, v):
        if u in graph and any(nbr == v for nbr, _ in graph[u]):
            return True
        if v in graph and any(nbr == u for nbr, _ in graph[v]):
            return True
        return False

    def get_neighbors(u):
        neighbors = []
        if u in graph:
            neighbors.extend([nbr for nbr, _ in graph[u]])
        for node, nbrs in graph.items():
            if any(nbr == u for nbr, _ in nbrs):
                neighbors.append(node)
        return list(set(neighbors))

    def backtrack(path):
        if len(path) == n:
            if has_edge(path[-1], path[0]):
                return path + [path[0]]
            return None

        current = path[-1]
        for neighbor in get_neighbors(current):
            if neighbor not in path:
                result = backtrack(path + [neighbor])
                if result:
                    return result
        return None

    for start in nodes:
        result = backtrack([start])
        if result:
            return result
    return None

all_nodes = list(pos.keys())
circuit = find_hamiltonian_circuit(all_nodes, pos)

for u, nbrs in graph.items():
    x1, y1 = pos[u]
    for v, label in nbrs:
        x2, y2 = pos[v]

        ax.plot([x1, x2], [y1, y2], color="black", alpha=0.3, linewidth=4, zorder=1)

        mx, my = (x1 + x2) / 2, (y1 + y2) / 2

        ax.text(
            mx,
            my + 0.15,
            label,
            fontsize=14,
            color="darkblue",
            ha="center",
            va="center",
            weight="bold",
            zorder=3,
        )

if circuit:
    print(f"Hamiltonian Circuit Present: {' -> '.join(circuit)}")
    plt.title(
        f"Hamiltonian Circuit: {' -> '.join(circuit)}", fontsize=14, color="green"
    )
    for i in range(len(circuit) - 1):
        u, v = circuit[i], circuit[i + 1]
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        ax.plot([x1, x2], [y1, y2], color="red", linewidth=8, alpha=0.8, zorder=2)
else:
    print("Hamiltonian Circuit NOT Present")
    plt.title("Hamiltonian Circuit NOT Present", fontsize=14, color="red")

for node, (x, y) in pos.items():
    ax.scatter(
        x,
        y,
        s=2000,
        color="lightyellow",
        edgecolors="black",
        linewidths=1.5,
        zorder=4,
    )
    ax.text(
        x,
        y,
        node,
        fontsize=12,
        fontweight="bold",
        ha="center",
        va="center",
        zorder=5,
    )

x_coords = [coords[0] for coords in pos.values()]
y_coords = [coords[1] for coords in pos.values()]
ax.set_xlim(min(x_coords) - 1, max(x_coords) + 1)
ax.set_ylim(min(y_coords) - 1, max(y_coords) + 1)

plt.axis("off")
plt.tight_layout()
plt.show()