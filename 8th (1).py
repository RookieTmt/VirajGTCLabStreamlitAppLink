import networkx as nx
import matplotlib.pyplot as plt
def build_from_nodes(path, G, avoid_repeat_edges=False):
    result = []
    used_edges = set()

    for i in range(len(path)-1):
        u, v = path[i], path[i+1]
        
        for k in G[u][v]:
            edge_id = (u, v, k)
            edge_id_rev = (v, u, k)
            
            if not avoid_repeat_edges or (edge_id not in used_edges and edge_id_rev not in used_edges):
                label = G[u][v][k]['label']
                result.append(f"{u} {label}")
                used_edges.add(edge_id)
                used_edges.add(edge_id_rev)
                break
                
    result.append(path[-1])
    return " ".join(result)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

G_g = nx.MultiGraph()
edges_g = [
    ('1', '3', 'a'), ('1', '4', 'b'), ('2', '5', 'c'), 
    ('5', '3', 'd'), ('2', '3', 'e'), ('4', '3', 'f')
]
for u, v, label in edges_g:
    G_g.add_edge(u, v, label=label)

pos_g = {
    '1': (2.5, 5), '2': (5, 3), '5': (0, 3), '4': (1, 0), '3': (4, 0)
}

ax_g = axes[0]
nx.draw_networkx_nodes(G_g, pos_g, node_size=1500, node_color='lightgray', ax=ax_g)
nx.draw_networkx_labels(G_g, pos_g, ax=ax_g)
nx.draw_networkx_edges(G_g, pos_g, ax=ax_g)

# Draw edge labels
edge_labels_g = {(u, v): d['label'] for u, v, k, d in G_g.edges(keys=True, data=True)}
nx.draw_networkx_edge_labels(G_g, pos_g, edge_labels=edge_labels_g, font_color='blue', ax=ax_g)

ax_g.set_title("Graph (g)")
ax_g.axis('off')


G_h = nx.MultiGraph()
edges_h = [
    ('1', '6', 'a'), ('1', '5', 'b'), ('6', '2', 'c'), ('6', '5', 'd'), 
    ('5', '2', 'e'), ('5', '3', 'f'), ('2', '4', 'g'), ('4', '3', 'h'), ('2', '3', 'i')
]
for u, v, label in edges_h:
    G_h.add_edge(u, v, label=label)

pos_h = {
    '1': (2, 5), '6': (0, 4), '2': (5, 4), '5': (0, 1), '3': (5, 1), '4': (3, -1)
}

ax_h = axes[1]
nx.draw_networkx_nodes(G_h, pos_h, node_size=1500, node_color='lightblue', ax=ax_h)
nx.draw_networkx_labels(G_h, pos_h, ax=ax_h)
nx.draw_networkx_edges(G_h, pos_h, ax=ax_h)

# Draw edge labels
edge_labels_h = {(u, v): d['label'] for u, v, k, d in G_h.edges(keys=True, data=True)}
nx.draw_networkx_edge_labels(G_h, pos_h, edge_labels=edge_labels_h, font_color='blue', ax=ax_h)

ax_h.set_title("Graph (h)")
ax_h.axis('off')


print("GRAPH (g)")
eulerian_circuit_g = ['1', '4', '3', '5', '2', '3', '1']
print("Eulerian Circuit:", build_from_nodes(eulerian_circuit_g, G_g, avoid_repeat_edges=True))

print("\nGRAPH (h)")
print("Eulerian Circuit: Does not exist (nodes 6 and 3 have odd degrees).")
eulerian_trail_h = ['6', '1', '5', '6', '2', '5', '3', '2', '4', '3']
print("Eulerian Trail:  ", build_from_nodes(eulerian_trail_h, G_h, avoid_repeat_edges=True))

plt.tight_layout()
plt.show()