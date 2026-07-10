import networkx as nx
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
g1 = nx.complete_graph(6)
nx.draw(g1, nx.circular_layout(g1), with_labels=True, node_color="pink", node_size=500)
plt.title("Complete Graph")

plt.subplot(2, 3, 2)
g2 = nx.cycle_graph(8)
nx.draw(g2, nx.circular_layout(g2), with_labels=True, node_color="skyblue", node_size=500)
plt.title("Cycle Graph")

plt.subplot(2, 3, 3)
g3 = nx.complete_bipartite_graph(3, 4)
left_nodes = [0, 1, 2]
nx.draw(g3, nx.bipartite_layout(g3, left_nodes), with_labels=True, node_color="red", node_size=500)
plt.title("Complete Bipartite ")

plt.subplot(2, 3, 4)
g4 = nx.wheel_graph(6)
nx.draw(g4, nx.shell_layout(g4, [[0], list(range(1, 6))]), with_labels=True, node_color="green", node_size=500)
plt.title("Wheel Graph")

plt.subplot(2, 3, 5)
g5 = nx.path_graph(5)
pos5 = {i: (i, 0) for i in range(5)}
nx.draw(g5, pos5, with_labels=True, node_color="brown", node_size=500)
plt.title("Path Graph")

plt.subplot(2, 3, 6)
g6 = nx.empty_graph(5)
pos6 = {i: (i, 0) for i in range(5)}
nx.draw(g6, pos6, with_labels=True, node_color="orange", node_size=500)
plt.title("Null Graph")

plt.tight_layout()
plt.show()