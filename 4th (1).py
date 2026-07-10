import networkx as nx
import matplotlib.pyplot as plt
import math

degree_sequence = [5, 5, 4, 4, 3, 3, 2, 2, 1, 1]
n = len(degree_sequence)

if sum(degree_sequence) % 2 != 0:
    raise ValueError("Sum of degrees must be even (Handshaking Lemma).")

G = nx.Graph()
G.add_nodes_from(range(n))

deg_list = [[degree_sequence[i], i] for i in range(n)]
graphs = []
titles = []
step = 1

while True:
    deg_list.sort(key=lambda x: x[0], reverse=True)
    
    if all(d == 0 for d, _ in deg_list):
        print("Graph construction complete.")
        break
        
    d, v = deg_list.pop(0)
    
    if d > len(deg_list):
        raise ValueError("Invalid degree sequence: degree too high.")
        
    edges_added = []
    for i in range(d):
        deg, u = deg_list[i]
        if deg <= 0:
            raise ValueError("Invalid degree sequence: not enough degrees left.")
            
        G.add_edge(v, u)
        edges_added.append(f"{v}-{u}")
        deg_list[i][0] -= 1 
        
    graphs.append(G.copy())
    titles.append(f"Step {step}: {v} -> {{{', '.join(edges_added)}}}")
    step += 1

pos = nx.circular_layout(range(n))
cols = 2
rows = math.ceil(len(graphs) / cols)

fig, axes = plt.subplots(rows, cols, figsize=(12, rows * 5))
axes = axes.flatten()

for i in range(len(graphs)):
    nx.draw(graphs[i], pos, ax=axes[i], with_labels=True, 
            node_color='lightgreen', node_size=700)
    axes[i].set_title(titles[i])

for i in range(len(graphs), len(axes)):
    axes[i].axis('off')

plt.tight_layout()
plt.show()