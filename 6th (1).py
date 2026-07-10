import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph()

edges = [
    (1, 4, 1),  
    (1, 2, 2),  
    (1, 3, 3),  
    (1, 6, 4),  
    (2, 4, 5),  
    (4, 5, 6),  
    (2, 5, 7),  
    (3, 5, 8), 
    (5, 6, 9), 
    (4, 6, 10),  
    (2, 3, 11),  
    (3, 6, 12),  
]
G.add_weighted_edges_from(edges)

pos = {
    1: (0, 4),  
    2: (-0.6, 1.8), 
    3: (0.6, 1.8),  
    4: (-2, 0),  
    5: (0, 0.6), 
    6: (2, 0), }

edge_labels_mapping = {
    (1, 4): "a",
    (1, 2): "b",
    (1, 3): "c",
    (1, 6): "d",
    (2, 4): "e",
    (4, 5): "f",
    (2, 5): "g",
    (3, 5): "h",
    (5, 6): "i",
    (4, 6): "j",
    (2, 3): "k",
    (3, 6): "l",
}
L = nx.line_graph(G)
plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=1500,
    node_color="lightblue",
    font_size=14,
    font_weight="bold",
    edgecolors="black",
)
nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels_mapping, font_size=12, font_color="red"
)
plt.title("Your Original Graph", fontsize=14, fontweight="bold")
plt.axis("off")
plt.subplot(1, 2, 2)
line_pos = nx.spring_layout(L, seed=42)
nx.draw(
    L,
    line_pos,
    with_labels=True,
    node_size=1200,
    node_color="lightgreen",
    font_size=10,
    edgecolors="black",
)
plt.title("Line Graph of Your Graph", fontsize=14, fontweight="bold")
plt.axis("off")

plt.tight_layout()
plt.show()