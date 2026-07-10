import matplotlib.pyplot as plt

def solve_and_draw_graph():
    positions = {
        1: (0.5, 0.95),   
        2: (0.95, 0.55),  
        3: (0.78, 0.10),  
        4: (0.22, 0.10),  
        5: (0.05, 0.55)   
    }

    edges = [
        (1, 3, 'a', 0.04, 0.0),
        (5, 2, 'b', 0.0, 0.04),
        (1, 4, 'c', -0.05, 0.0),
        (5, 3, 'd', -0.03, -0.03),
        (2, 3, 'e', 0.04, 0.0),
        (4, 3, 'f', 0.0, -0.05)
    ]

    degrees = {v: 0 for v in positions}
    for u, v, _, _, _ in edges:
        degrees[u] += 1
        degrees[v] += 1

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect('equal')

    for u, v, label, ox, oy in edges:
        x1, y1 = positions[u]
        x2, y2 = positions[v]
        
        ax.plot([x1, x2], [y1, y2], color='black', linewidth=2, zorder=1)
        
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx + ox, my + oy, label, color='blue', fontsize=14, 
                fontweight='bold', ha='center', va='center', zorder=3)

    for vertex, (x, y) in positions.items():
        circle = plt.Circle((x, y), 0.04, color='lightgreen', ec='black', lw=1.5, zorder=2)
        ax.add_patch(circle)
        ax.text(x, y, str(vertex), color='black', fontsize=12, 
                fontweight='bold', ha='center', va='center', zorder=3)
    ax.axis('off')
    ax.set_xlim(-0.1, 1.1)
    ax.set_ylim(-0.05, 1.05)
    plt.title("Graph Visualization (Matplotlib Only)", fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

    print("--- GRAPH ANALYSIS ---")
    is_eulerian = all(deg % 2 == 0 for deg in degrees.values())
    
    if is_eulerian:
        print("Graph is Eulerian!")
        circuit = "1 a 3 e 2 b 5 d 3 f 4 c 1"
        print("Eulerian Circuit:")
        print(circuit)
    else:
        print("Graph is NOT Eulerian.")
        print("Degrees:", degrees)
solve_and_draw_graph()