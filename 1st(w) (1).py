import matplotlib.pyplot as plt
import math

def draw_graph(ax, title, nodes, edges, pos, color):
    for edge in edges:
        p1, p2 = pos[edge[0]], pos[edge[1]]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='gray', zorder=1, alpha=0.6)
    x_coords = [p[0] for p in pos.values()]
    y_coords = [p[1] for p in pos.values()]
    ax.scatter(x_coords, y_coords, s=500, c=color, edgecolors='black', zorder=2)
    for node, (x, y) in pos.items():
        ax.text(x, y, str(node), fontsize=12, ha='center', va='center', fontweight='bold')
    
    ax.set_title(title)
    ax.axis('off')
    ax.set_aspect('equal')

plt.figure(figsize=(15, 10))
n = 6
nodes = list(range(n))
edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
pos = {i: (math.cos(2*math.pi*i/n), math.sin(2*math.pi*i/n)) for i in nodes}
draw_graph(plt.subplot(2, 3, 1), "Complete Graph (K6)", nodes, edges, pos, "pink")
n = 8
nodes = list(range(n))
edges = [(i, (i + 1) % n) for i in nodes]
pos = {i: (math.cos(2*math.pi*i/n), math.sin(2*math.pi*i/n)) for i in nodes}
draw_graph(plt.subplot(2, 3, 2), "Cycle Graph (C8)", nodes, edges, pos, "skyblue")
n, m = 3, 4
nodes = list(range(n + m))
edges = [(i, j) for i in range(n) for j in range(n, n + m)]
pos = {**{i: (0, -i + (n-1)/2) for i in range(n)}, 
       **{i + n: (1, -i + (m-1)/2) for i in range(m)}}
draw_graph(plt.subplot(2, 3, 3), "Complete Bipartite (3,4)", nodes, edges, pos, "red")
n = 5
nodes = list(range(n + 1))
edges = [(0, i) for i in range(1, n + 1)] 
edges += [(i, i % n + 1) for i in range(1, n + 1)] 
pos = {0: (0, 0)} # center
pos.update({i: (math.cos(2*math.pi*(i-1)/n), math.sin(2*math.pi*(i-1)/n)) for i in range(1, n+1)})
draw_graph(plt.subplot(2, 3, 4), "Wheel Graph", nodes, edges, pos, "green")

n = 5
nodes = list(range(n))
edges = [(i, i + 1) for i in range(n - 1)]
pos = {i: (i, 0) for i in nodes}
draw_graph(plt.subplot(2, 3, 5), "Path Graph", nodes, edges, pos, "brown")

n = 5
nodes = list(range(n))
edges = []
pos = {i: (i, 0) for i in nodes}
draw_graph(plt.subplot(2, 3, 6), "Null Graph", nodes, edges, pos, "orange")

plt.tight_layout()
plt.show()