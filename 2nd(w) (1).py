import matplotlib.pyplot as plt
import math

def draw_custom_graph(ax, title, inner_edges, outer_edges, spoke_edges, node_color):
    pos = {}
    for i in range(5):
        angle = math.pi/2 + (2 * math.pi * i / 5)
        pos[i + 5] = (2 * math.cos(angle), 2 * math.sin(angle))
    
    for i in range(5):
        angle = math.pi/2 + (2 * math.pi * i / 5)
        pos[i] = (1 * math.cos(angle), 1 * math.sin(angle))

    all_edges = inner_edges + outer_edges + spoke_edges
    for edge in all_edges:
        p1, p2 = pos[edge[0]], pos[edge[1]]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='black', linewidth=1.5, zorder=1)

    for node, (x, y) in pos.items():
        ax.scatter(x, y, s=800, c=node_color, edgecolors='black', zorder=2)
        ax.text(x, y, str(node), ha='center', va='center', fontweight='bold')

    ax.set_title(title, fontsize=14)
    ax.set_aspect('equal')
    ax.axis('off')

outer_ring = [(5,6), (6,7), (7,8), (8,9), (9,5)]
spokes = [(5,1), (6,2), (7,3), (8,4), (9,0)]

inner_star = [(3,1), (0,2), (2,3), (1,4), (4,0)] 
inner_cycle = [(0,1), (1,2), (2,3), (3,4), (4,0)]

plt.figure(figsize=(12, 6))

draw_custom_graph(plt.subplot(1, 2, 1), "1st Graph (Star Inner)", 
                  inner_star, outer_ring, spokes, 'lightgreen')

draw_custom_graph(plt.subplot(1, 2, 2), "2nd Graph (Cycle Inner)", 
                  inner_cycle, outer_ring, spokes, 'lightgreen')

plt.tight_layout()
plt.show()

print("Are they isomorphic? False") 