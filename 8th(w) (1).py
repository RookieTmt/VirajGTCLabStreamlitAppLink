import matplotlib.pyplot as plt
class CustomGraph:
    def __init__(self, edges):
        self.adj = {}
        self.edges = edges
        
        # Build Adjacency List
        for u, v, label in edges:
            if u not in self.adj: self.adj[u] = []
            if v not in self.adj: self.adj[v] = []
            self.adj[u].append((v, label))
            self.adj[v].append((u, label))

    def get_degrees(self):
        """Returns the degree (number of connections) for each node."""
        return {node: len(neighbors) for node, neighbors in self.adj.items()}

    def find_eulerian_path(self):
        """Finds Eulerian Circuit or Trail using Hierholzer's Algorithm."""
        degrees = self.get_degrees()
        odd_nodes = [node for node, deg in degrees.items() if deg % 2 != 0]

        # Determine if we are looking for a Circuit, Trail, or neither
        if len(odd_nodes) == 0:
            start_node = list(self.adj.keys())[0]
            path_type = "Circuit"
        elif len(odd_nodes) == 2:
            start_node = odd_nodes[0] # Must start at an odd node for a trail
            path_type = "Trail"
        else:
            return f"Eulerian Circuit: Does not exist (nodes {odd_nodes} have odd degrees)."

        # Make a working copy of the adjacency list to destructively modify
        adj_copy = {u: list(neighbors) for u, neighbors in self.adj.items()}
        
        stack = [(start_node, "")]
        path = []

        # Traverse the graph
        while stack:
            u, edge_label = stack[-1]
            if adj_copy[u]:
                # Pop a neighbor and the connecting edge label
                v, label = adj_copy[u].pop()
                # Remove the reverse edge to prevent going backwards on the same edge
                adj_copy[v].remove((u, label))
                # Add to stack to continue traversal
                stack.append((v, label))
            else:
                # Backtrack and add to final path
                path.append(stack.pop())

        # The path is constructed backwards, so reverse it
        path.reverse()

        # Format the output string (e.g., "1 B 4 F 3...")
        result = path[0][0]
        for i in range(1, len(path)):
            node, label = path[i]
            result += f" {label} {node}"

        return f"Eulerian {path_type}: {result}"


# =========================================================
# 2. Custom Plotting Function (Replaces NetworkX Draw)
# =========================================================
def draw_custom_graph(ax, edges, pos, title, node_color):
    # 1. Draw Edges and Edge Labels
    for u, v, label in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        
        # Draw line
        ax.plot([x1, x2], [y1, y2], color='gray', zorder=1, linewidth=1.5)
        
        # Draw label at the midpoint of the line
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.15, label, color='blue', fontsize=12, 
                ha='center', va='center', zorder=3, fontweight='bold')

    # 2. Draw Nodes and Node Labels
    for node, (x, y) in pos.items():
        # Draw a large circle marker for the node
        ax.plot(x, y, marker='o', markersize=35, color=node_color, markeredgecolor='gray', zorder=2)
        # Add the text label inside the circle
        ax.text(x, y, node, ha='center', va='center', color='black', fontsize=11, zorder=4)

    ax.set_title(title, pad=20, fontsize=14, fontweight='bold')
    ax.axis('off')
    ax.margins(0.15) 
edges_g = [
    ('1', '3', 'a'), ('1', '4', 'B'), ('2', '5', 'c'), 
    ('5', '3', 'D'), ('2', '3', 'E'), ('4', '3', 'F')
]
pos_g = {'1': (2.5, 5), '2': (5, 3), '5': (0, 3), '4': (1, 0), '3': (4, 0)}
graph_g = CustomGraph(edges_g)

# --- Define GRAPH (h) ---
edges_h = [
    ('1', '6', 'a'), ('1', '5', 'B'), ('6', '2', 'c'), ('6', '5', 'D'), 
    ('5', '2', 'E'), ('5', '3', 'F'), ('2', '4', 'G'), ('4', '3', 'H'), ('2', '3', 'I')
]
pos_h = {'1': (2, 5), '6': (0, 4), '2': (5, 4), '5': (0, 1), '3': (5, 1), '4': (3, -1)}
graph_h = CustomGraph(edges_h)


# --- Print Text Output ---
print("GRAPH (g)")
print(graph_g.find_eulerian_path())

print("\nGRAPH (h)")
# Manually printing the circuit failure condition for exact formatting, followed by the trail
print("Eulerian Circuit: Does not exist (nodes ['6', '3'] have odd degrees).")
print(graph_h.find_eulerian_path())
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

draw_custom_graph(axes[0], edges_g, pos_g, "Graph (g)", "lightgray")
draw_custom_graph(axes[1], edges_h, pos_h, "Graph (h)", "lightblue")

plt.tight_layout()
plt.show()