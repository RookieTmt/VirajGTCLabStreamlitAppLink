import networkx as nx
import matplotlib.pyplot as plt

def print_euler_circuit(G, graph_name):
    print(f"\n{graph_name}")
    if not nx.is_eulerian(G):
        print("Graph is NOT Eulerian")
        print("Degrees of vertices:")
        for node in G.nodes():
            print(f"Vertex {node}: degree {G.degree(node)}")
        return
    
    print("Graph is Eulerian")
    print("Eulerian Circuit:")
    circuit = list(nx.eulerian_circuit(G, keys=True))
    
    result = []
    for u, v, k in circuit:
        label = G[u][v][k]['label']
        result.append(str(u))
        result.append(label)
    
    result.append(str(circuit[-1][1]))
    print(" ".join(result))

G_star = nx.MultiGraph()

edges_star = [
    ('1', '3', 'a'),
    ('5', '2', 'B'),
    ('1', '4', 'C'),
    ('5', '3', 'D'),
    ('2', '3', 'E'),
    ('4', '3', 'F')
]

for u, v, label in edges_star:
    G_star.add_edge(u, v, label=label)
pos_star = {
    '1': (0.5, 1.0),    
    '2': (1.0, 0.4),    
    '3': (0.8, 0.0),    
    '4': (0.2, 0.0),    
    '5': (0.0, 0.4)     
}

plt.figure(figsize=(6, 6))
ax = plt.gca()

nx.draw_networkx_nodes(G_star, pos_star, node_size=1500, node_color='lightgreen', ax=ax)
nx.draw_networkx_labels(G_star, pos_star, font_size=12, font_weight='bold', ax=ax)

nx.draw_networkx_edges(G_star, pos_star, width=2, ax=ax)

edge_labels = {
    (u, v): d['label'] 
    for u, v, k, d in G_star.edges(keys=True, data=True)
}
nx.draw_networkx_edge_labels(G_star, pos_star, edge_labels=edge_labels, font_size=12, font_color='blue', ax=ax)

plt.title("Graph from Image (g)")
plt.axis('off')
plt.tight_layout()
plt.show()
print_euler_circuit(G_star, "GRAPH (g)")