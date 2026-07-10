import networkx as nx
import matplotlib.pyplot as plt

original_edges = [(1, 5), (1, 6), (1, 3), (5, 6), (5, 2), (5, 3), (2, 3), (4, 3), (4, 6)]
pos = {
    1: (4, 6),                                                                                                         
    5: (9, 5),                                                                                                      
    6: (0, 3),                                                                                                              
    4: (5.5, 1),                                                                                                             
    2: (2, 0),                                                                       
    3: (8.5, 0)
}

def draw_custom_graph(ax, G, title):
    nx.draw(G, pos, ax=ax, with_labels=True, 
            node_color='lightgreen', node_size=800, 
            edge_color='black', width=1.5, 
            font_size=10, font_color='white')
    ax.set_title(title, fontsize=12, pad=10)
    

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

G1 = nx.Graph()
G1.add_edges_from(original_edges)
draw_custom_graph(axes[0], G1, "1. Original Graph")

G2 = G1.copy()
G2.remove_edges_from([(1, 5), (5, 6), (2, 3),(1,3)])
draw_custom_graph(axes[1], G2, "2.Spanning subgraph ")

G3 = G1.copy()
G3.remove_nodes_from([2,1])
G3.remove_edges_from([(1, 5), (5, 6), (2, 3)])
draw_custom_graph(axes[2], G3, "3. Induced Subgraph")

G4 = G1.copy()
G4.remove_nodes_from([2, 5,3])
remaining_edges_to_remove = [(1, 5), (1, 3), (4, 3)]
G4.remove_edges_from(remaining_edges_to_remove)
draw_custom_graph(axes[3], G4, "4. Edge Induced Subgraph")

plt.tight_layout()
plt.show()