import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
nodes = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
G.add_nodes_from(nodes)
edges = [
    ('a', 'b'), ('a', 'i'),
    ('b', 'c'), ('b', 'h'), ('b', 'i'),
    ('c', 'd'), ('c', 'g'), ('c', 'h'),
    ('d', 'e'), ('d', 'f'), ('d', 'g'),
    ('e', 'f'),
    ('f', 'g'), ('f', 'i'),
    ('g', 'h'),
    ('h', 'i')]
G.add_edges_from(edges)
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
vertex_colors = {
    'a': 'red', 'd': 'red', 'h': 'red',
    'b': 'green', 'e': 'green', 'g': 'green',
    'c': 'blue', 'f': 'blue',
    'i': 'yellow'}
color_list = [vertex_colors[node] for node in G.nodes()]
plt.figure(figsize=(15, 6.5))
plt.subplot(1, 2, 1)
nx.draw(G, pos, 
        with_labels=True, 
        node_color='lightgray', 
        node_size=1200,
        edge_color='black',
        font_size=14, 
        font_weight='bold', 
        width=2)
plt.title("Original Graph (Exp: 11)", fontsize=14, fontweight='bold')
plt.subplot(1, 2, 2)
nx.draw(G, pos, 
        with_labels=True, 
        node_color=color_list, 
        node_size=1200,
        edge_color='black',
        font_size=14, 
        font_weight='bold', 
        width=2)
plt.title("Proper Vertex Colored Graph (4 Colors)", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()
