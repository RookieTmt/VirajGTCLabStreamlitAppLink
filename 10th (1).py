import matplotlib.pyplot as plt
import networkx as nx

fig, ax = plt.subplots(figsize=(8, 8))

G = nx.MultiGraph()
edges = [
    ("1", "2", "g"),
    ("1", "3", "a"),
    ("1", "4", "c"),
    ("5", "2", "b"),
    ("5", "3", "d"),
    ("4", "3", "f"),
    ("2", "3", "e"),
]
for u, v, label in edges:
    G.add_edge(u, v, label=label)

pos = {
    "1": (0, 4),  
    "5": (-3, 2),  
    "2": (3, 2), 
    "4": (-1.5, -1),  
    "3": (1.5, -1),  
}
nx.draw_networkx_nodes(G, pos, node_size=1500, node_color="lightyellow", ax=ax)
nx.draw_networkx_labels(G, pos, font_size=12, font_weight="bold", ax=ax)

nx.draw_networkx_edges(G, pos, width=1.5, alpha=0.6, ax=ax)

edge_labels = {(u, v): d["label"] for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels, font_size=11, font_color="darkblue", ax=ax
)


def find_hamiltonian_circuit(G):
    n = len(G.nodes())
    nodes = list(G.nodes())

    def backtrack(path):
        if len(path) == n:
            if G.has_edge(path[-1], path[0]):
                return path + [path[0]]
            return None

        current = path[-1]
        for neighbor in G.neighbors(current):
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
circuit = find_hamiltonian_circuit(G)

if circuit is None:
    print("Hamiltonian Circuit NOT Present")
    plt.title("Hamiltonian Circuit NOT Present", fontsize=14, color="red")
else:
    print(f"Hamiltonian Circuit Present: {' -> '.join(circuit)}")
    cycle_edges = list(zip(circuit, circuit[1:]))
    nx.draw_networkx_edges(
        G, pos, edgelist=cycle_edges, edge_color="red", width=4, ax=ax
    )
    plt.title(
        f"Hamiltonian Circuit: {' -> '.join(circuit)}", fontsize=14, color="green"
    )

plt.axis("off")
plt.tight_layout()
plt.show()