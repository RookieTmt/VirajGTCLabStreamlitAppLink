import matplotlib.pyplot as plt
import math

degree_sequence = [5, 5, 4, 4, 3, 3, 2, 2, 1, 1]
n = len(degree_sequence)

if sum(degree_sequence) % 2 != 0:
    raise ValueError("Sum must be even")

edges_list = []
deg_list = [[degree_sequence[i], i] for i in range(n)]
graphs_snapshots = []
titles = []
step = 1

while True:
    deg_list.sort(key=lambda x: x[0], reverse=True)
    
    if all(d == 0 for d, _ in deg_list):
        break
        
    d, v = deg_list.pop(0)
    
    if d > len(deg_list):
        raise ValueError("Invalid degree sequence")
        
    edges_added = []
    for i in range(d):
        deg, u = deg_list[i]
        edges_list.append((v, u))
        edges_added.append(f"{v}-{u}")
        deg_list[i][0] -= 1
        
    graphs_snapshots.append(list(edges_list)) 
    titles.append(f"Step {step}: {v} -> {{{', '.join(edges_added)}}}")
    step += 1

def draw_graph_manual(edges, title, pos, ax):
    for u, v in edges:
        x = [pos[u][0], pos[v][0]]
        y = [pos[u][1], pos[v][1]]
        ax.plot(x, y, color='black', zorder=1)
    
    for node, (nx, ny) in pos.items():
        ax.scatter(nx, ny, s=500, color='lightgreen', edgecolors='black', zorder=2)
        ax.text(nx, ny, str(node), ha='center', va='center', fontweight='bold')
    
    ax.set_title(title)
    ax.axis('off')

pos = {}
for i in range(n):
    angle = 2 * math.pi * i / n
    pos[i] = (math.cos(angle), math.sin(angle))

cols = 2
rows = math.ceil(len(graphs_snapshots) / cols)
fig, axes = plt.subplots(rows, cols, figsize=(12, rows * 5))
axes = axes.flatten()

for i in range(len(graphs_snapshots)):
    draw_graph_manual(graphs_snapshots[i], titles[i], pos, axes[i])

for i in range(len(graphs_snapshots), len(axes)):
    axes[i].axis('off')

plt.tight_layout()
plt.show()