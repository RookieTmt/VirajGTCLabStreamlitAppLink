import math
import tkinter as tk

# 1. Graph Definition & Data Structures
graph = {
    'A': {'B': 6, 'G': 15},
    'B': {'A': 6, 'D': 5, 'C': 11},
    'C': {'B': 11, 'D': 17, 'F': 9, 'G': 25},
    'D': {'B': 5, 'C': 17, 'E': 22},
    'E': {'D': 22, 'F': 10},
    'F': {'E': 10, 'C': 9, 'G': 12},
    'G': {'A': 15, 'C': 25, 'F': 12}
}

nodes = list(graph.keys())
start = 'A'
end = 'E'

dist = {node: math.inf for node in nodes}
prev = {node: None for node in nodes}
dist[start] = 0

visited = []
table = []

# 2. Dijkstra's Algorithm Implementation
while len(visited) < len(nodes):
    u = min((n for n in nodes if n not in visited), key=lambda x: dist[x])
    visited.append(u)
    
    for v in graph[u]:
        if v not in visited:
            if dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]
                prev[v] = u
                
    row = [u, " ".join(visited)]
    for n in nodes:
        row.append(dist[n] if dist[n] != math.inf else "∞")
        
    unvisited = {n: dist[n] for n in nodes if n not in visited}
    next_node = min(unvisited, key=unvisited.get) if unvisited else "-"
    row.append(next_node)
    table.append(row)

# 3. Print Dijkstra Table to Console
print("\nDijkstra Table:\n")
header = ["S", "S'"] + nodes + ["Ui+1"]
print("{:<3} {:<20} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5}".format(*header))
for row in table:
    print("{:<3} {:<20} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5} {:<5}".format(*row))

path = []
cur = end
while cur:
    path.append(cur)
    cur = prev[cur]
path.reverse()

print("\nShortest Path:", path)
print("Total Distance:", dist[end])

shortest_edges = list(zip(path, path[1:]))
pos = {
    'A': (150, 300),
    'B': (325, 120),
    'C': (500, 300),
    'D': (675, 120),
    'E': (850, 300),
    'F': (675, 480),
    'G': (325, 480)
}

def draw_graph(canvas, offset_x=0, highlight_path=False):
    """Helper function to draw the graph on a specific side of the canvas."""
    # Track unique edges to prevent double rendering text
    drawn_edges = set()
    
    for u in graph:
        for v, weight in graph[u].items():
            edge_key = tuple(sorted((u, v)))
            if edge_key in drawn_edges:
                continue
            drawn_edges.add(edge_key)
            
            x1, y1 = pos[u][0] + offset_x, pos[u][1]
            x2, y2 = pos[v][0] + offset_x, pos[v][1]
            
            is_shortest = highlight_path and ((u, v) in shortest_edges or (v, u) in shortest_edges)
            color = "red" if is_shortest else "#A0A0A0"
            width = 4 if is_shortest else 2
            
            canvas.create_line(x1, y1, x2, y2, fill=color, width=width)
            
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            canvas.create_rectangle(mx-10, my-10, mx+10, my+10, fill="white", outline="")
            canvas.create_text(mx, my, text=str(weight), font=("Arial", 10, "bold"), fill="black")

    r = 25  
    for node, (nx, ny) in pos.items():
        x = nx + offset_x
        canvas.create_oval(x-r, ny-r, x+r, ny+r, fill="#4A90E2", outline="white", width=2)
        canvas.create_text(x, ny, text=node, font=("Arial", 12, "bold"), fill="white")

root = tk.Tk()
root.title("Dijkstra Graph Visualization")

canvas = tk.Canvas(root, width=1200, height=600, bg="white")
canvas.pack()

draw_graph(canvas, offset_x=0, highlight_path=False)
canvas.create_text(300, 40, text="Original Graph", font=("Arial", 16, "bold"), fill="black")

draw_graph(canvas, offset_x=600, highlight_path=True)
path_str = " → ".join(path)
canvas.create_text(900, 40, text=f"Shortest Path: {path_str}", font=("Arial", 16, "bold"), fill="black")

canvas.create_line(600, 0, 600, 600, fill="#E0E0E0", width=2)

root.mainloop()