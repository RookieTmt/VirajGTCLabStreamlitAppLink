import matplotlib.pyplot as plt

original_pos = {
    1: (4, 6), 5: (9, 5), 6: (0, 3), 
    4: (5.5, 1), 2: (2, 0), 3: (8.5, 0)
}
original_edges = [(1, 5), (1, 6), (1, 3), (5, 6), (5, 2), (5, 3), (2, 3), (4, 3), (4, 6)]

def draw_manual_graph(ax, title, nodes, edges, pos_map):
    for edge in edges:
        if edge[0] in nodes and edge[1] in nodes:
            p1, p2 = pos_map[edge[0]], pos_map[edge[1]]
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='black', linewidth=1.5, zorder=1)
    
    for node in nodes:
        x, y = pos_map[node]
        ax.scatter(x, y, s=800, c='lightgreen', edgecolors='black', zorder=2)
        ax.text(x, y, str(node), ha='center', va='center', color='black', fontweight='bold')
    
    ax.set_title(title, fontsize=12)
    ax.set_xlim(-1, 10)
    ax.set_ylim(-1, 7)
    ax.axis('off')

nodes1 = list(original_pos.keys())
edges1 = original_edges

nodes2 = list(original_pos.keys())
remove_edges2 = [(1, 5), (5, 6), (2, 3), (1, 3)]
edges2 = [e for e in original_edges if e not in remove_edges2]

nodes3 = [n for n in original_pos.keys() if n not in [2, 1]]
edges3 = [e for e in original_edges if e[0] in nodes3 and e[1] in nodes3]

nodes4 = [n for n in original_pos.keys() if n not in [2, 5, 3]]
edges4 = [e for e in original_edges if e[0] in nodes4 and e[1] in nodes4]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

draw_manual_graph(axes[0], "1. Original Graph", nodes1, edges1, original_pos)
draw_manual_graph(axes[1], "2. Spanning Subgraph", nodes2, edges2, original_pos)
draw_manual_graph(axes[2], "3. Induced Subgraph", nodes3, edges3, original_pos)
draw_manual_graph(axes[3], "4. Edge Induced Subgraph", nodes4, edges4, original_pos)

plt.tight_layout()
plt.show()