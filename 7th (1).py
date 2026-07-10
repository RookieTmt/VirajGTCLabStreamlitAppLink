import networkx as nx
import matplotlib.pyplot as plt
import math
graph = {
    'A': {'B': 6, 'G': 15},
    'B': {'A': 6, 'D': 5, 'C': 11},
    'C': {'B': 11, 'D': 17, 'F': 9, 'G': 25},
    'D': {'B': 5, 'C': 17, 'E': 22},
    'E': {'D': 22, 'F': 10},
    'F': {'E': 10, 'C': 9, 'G': 12},
    'G': {'A': 15, 'C': 25, 'F': 12}}
nodes = list(graph.keys())
start = 'A'
end = 'E'
dist = {node: math.inf for node in nodes}
prev = {node: None for node in nodes}
dist[start] = 0
visited = []
table = []
while len(visited) < len(nodes):
    u = min((n for n in nodes if n not in visited), key=lambda x: dist[x])
    visited.append(u)
    for v in graph[u]:
        if v not in visited:
            if dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]
                prev[v] = u
    row = [u, " ".join(visited)]
    for n in nodes:
        row.append(dist[n] if dist[n] != math.inf else "∞")
    unvisited = {n: dist[n] for n in nodes if n not in visited}
    next_node = min(unvisited, key=unvisited.get) if unvisited else "-"
    row.append(next_node)
    table.append(row)
print("\nDijkstra Table:\n")
header = ["S", "S'"] + nodes + ["Ui+1"]
print("{:<3} {:<20} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5}".format(*header))
for row in table:
    print("{:<3} {:<20} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5}".format(*row))
path = []
cur = end
while cur:
    path.append(cur)
    cur = prev[cur]
path.reverse()
print("\nShortest Path:", path)
print("Total Distance:", dist[end])
G = nx.Graph()
for u in graph:
    for v, w in graph[u].items():
        G.add_edge(u, v, weight=w)
pos = {
    'A': (-2, 0),
    'B': (-1, 1),
    'D': (1, 1),
    'E': (2, 0),
    'F': (1, -1),
    'G': (-1, -1),
    'C': (0, 0)}
edge_labels = nx.get_edge_attributes(G, 'weight')
shortest_edges = list(zip(path, path[1:]))
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
nx.draw(G, pos, with_labels=True, node_size=1500)
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title("Original Graph")
plt.subplot(1, 2, 2)
nx.draw(G, pos, with_labels=True, node_size=1500)
nx.draw_networkx_edges(
    G, pos,
    edgelist=shortest_edges,
    edge_color='red',
    width=3)
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
plt.title(f"Shortest Path: {' → '.join(path)}")
plt.tight_layout()
plt.show()