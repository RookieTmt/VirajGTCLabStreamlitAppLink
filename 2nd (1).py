import networkx as nx
import matplotlib.pyplot as plt
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1) 
plt.title("1st Graph")
G = nx.Graph()

G.add_edge(3,1)
G.add_edge(0,2)
G.add_edge(2,3)
G.add_edge(1,4)
G.add_edge(4,0)

G.add_edge(5,6)
G.add_edge(6,7)
G.add_edge(7,8)
G.add_edge(8,9)
G.add_edge(9,5)

G.add_edge(5,1)
G.add_edge(6,2)
G.add_edge(7,3)
G.add_edge(8,4)
G.add_edge(9,0)

outer_ring = [5, 6, 7, 8, 9]
inner_ring = [0, 1, 2, 3, 4]
pos = nx.shell_layout(G, nlist=[inner_ring, outer_ring])

nx.draw(G, pos, 
        with_labels=True, 
        node_color='lightgreen', 
        node_size=800, 
        font_weight='bold')



plt.subplot(1, 2, 2)
plt.title("2nd Graph")
G = nx.Graph()

G.add_edge(0,1)
G.add_edge(1,2)
G.add_edge(2,3)
G.add_edge(3,4)
G.add_edge(4,0)

G.add_edge(5,6)
G.add_edge(6,7)
G.add_edge(7,8)
G.add_edge(8,9)
G.add_edge(9,5)

G.add_edge(5,1)
G.add_edge(6,2)
G.add_edge(7,3)
G.add_edge(8,4)
G.add_edge(9,0)

outer_ring = [5, 6, 7, 8, 9]
inner_ring = [0, 1, 2, 3, 4]
pos = nx.shell_layout(G, nlist=[inner_ring, outer_ring])

nx.draw(G, pos, 
        with_labels=True, 
        node_color='lightgreen', 
        node_size=800, 
        font_weight='bold')

plt.tight_layout()
plt.show()
print(nx.is_isomorphic(G,G))