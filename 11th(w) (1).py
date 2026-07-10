import matplotlib.pyplot as plt
pos = {
    'a': (0, 1),
    'b': (2, 2),
    'i': (2, 0),
    'h': (3.5, 1.2),
    'c': (5, 2),
    'g': (5, 1),
    'f': (6.5, 0.8),
    'd': (8, 2),
    'e': (8, 0)}
edges = [
    ('a', 'b'), ('a', 'i'),
    ('b', 'c'), ('b', 'h'), ('b', 'i'),
    ('c', 'd'), ('c', 'g'), ('c', 'h'),
    ('d', 'e'), ('d', 'f'), ('d', 'g'),
    ('e', 'f'),
    ('f', 'g'), ('f', 'i'),
    ('g', 'h'),
    ('h', 'i')]
vertex_colors = {
    'a': 'red', 'd': 'red', 'h': 'red',
    'b': 'green', 'e': 'green', 'g': 'green',
    'c': 'blue', 'f': 'blue',
    'i': 'yellow'}
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.5))
def draw_custom_graph(ax, use_colors=False):
    for u, v in edges:
        x_coords = [pos[u][0], pos[v][0]]
        y_coords = [pos[u][1], pos[v][1]]
        ax.plot(x_coords, y_coords, color='black', linewidth=2, zorder=1)
    for node, (x, y) in pos.items():
        node_color = vertex_colors[node] if use_colors else 'lightgray'
        ax.scatter(x, y, color=node_color, s=1200, edgecolors='black', linewidths=1.5, zorder=2)
        ax.text(x, y, node, fontsize=14, fontweight='bold', ha='center', va='center', zorder=3)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-0.5, 2.5)
    ax.axis('off')
draw_custom_graph(ax1, use_colors=False)
ax1.set_title("Original Graph (Exp: 11)", fontsize=14, fontweight='bold')
draw_custom_graph(ax2, use_colors=True)
ax2.set_title("Proper Vertex Colored Graph", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()
