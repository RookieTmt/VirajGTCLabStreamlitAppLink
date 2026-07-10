import networkx as nx
import matplotlib.pyplot as plt
import math

# Define all edges from the image
edges = [
    ('B', 'D', 5), ('A', 'B', 6), ('C', 'F', 9), ('E', 'F', 10),
    ('B', 'C', 11), ('G', 'F', 12), ('A', 'G', 15), ('C', 'D', 17),
    ('D', 'E', 22), ('G', 'C', 25)
]

# Manual layout to match your image structure
pos = {
    'A': (0, 1), 'B': (1, 2), 'D': (3, 2), 'E': (4, 1),
    'C': (2, 1), 'G': (1, 0), 'F': (3, 0)
}

# Kruskal's Logic with Step Recording
parent = {node: node for node in pos.keys()}
def find(i):
    if parent[i] == i: return i
    return find(parent[i])

def union(i, j):
    root_i, root_j = find(i), find(j)
    if root_i != root_j:
        parent[root_i] = root_j
        return True
    return False

steps = []
selected_edges = []
total_weight = 0

# Process sorted edges
for u, v, w in edges:
    if union(u, v):
        selected_edges.append((u, v, w))
        total_weight += w
        steps.append(list(selected_edges))

# Visualization
cols = 3
rows = math.ceil(len(steps) / cols)
fig, axes = plt.subplots(rows, cols, figsize=(15, rows * 4))
axes = axes.flatten()

for i, current_edges in enumerate(steps):
    G_step = nx.Graph()
    G_step.add_nodes_from(pos.keys())
    
    # Add all edges up to this step
    for u, v, w in current_edges:
        G_step.add_edge(u, v, weight=w)
        
    ax = axes[i]
    # Draw nodes
    nx.draw_networkx_nodes(G_step, pos, node_color='lightgreen', node_size=600, ax=ax)
    nx.draw_networkx_labels(G_step, pos, font_weight='bold', ax=ax)
    
    # Draw existing edges in black, latest edge in red
    all_edges = list(G_step.edges())
    if all_edges:
        prev_edges = all_edges[:-1]
        latest_edge = [all_edges[-1]]
        nx.draw_networkx_edges(G_step, pos, edgelist=prev_edges, edge_color='black', width=1.5, ax=ax)
        nx.draw_networkx_edges(G_step, pos, edgelist=latest_edge, edge_color='red', width=3, ax=ax)
    
    labels = nx.get_edge_attributes(G_step, 'weight')
    nx.draw_networkx_edge_labels(G_step, pos, edge_labels=labels, ax=ax, font_size=8)
    
    ax.set_title(f"Step {i+1}: Weight {sum(e[2] for e in current_edges)}")
    ax.axis('off')

# Hide unused subplots
for j in range(len(steps), len(axes)):
    axes[j].axis('off')

plt.tight_layout()
plt.show()
print(f"Final MST Total Weight: {total_weight}")