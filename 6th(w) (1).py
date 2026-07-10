import math
import matplotlib.pyplot as plt

nodes = {
    1: (0.0, 4.0),
    2: (-0.6, 1.8),
    3: (0.6, 1.8),
    4: (-2.0, 0.0),
    5: (0.0, 0.6),
    6: (2.0, 0.0),
}

edges = [
    (1, 4, "a"),
    (1, 2, "b"),
    (1, 3, "c"),
    (1, 6, "d"),
    (2, 4, "e"),
    (4, 5, "f"),
    (2, 5, "g"),
    (3, 5, "h"),
    (5, 6, "i"),
    (4, 6, "j"),
    (2, 3, "k"),
    (3, 6, "l"),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

for n, (x, y) in nodes.items():
    ax1.plot(x, y, "o", mfc="lightblue", mec="black", ms=35, zorder=3)
    ax1.text(
        x, y, str(n), ha="center", va="center", fontsize=14, weight="bold", zorder=4
    )

for u, v, label in edges:
    x1, y1 = nodes[u]
    x2, y2 = nodes[v]
    ax1.plot([x1, x2], [y1, y2], color="black", zorder=1)
    ax1.text(
        (x1 + x2) / 2,
        (y1 + y2) / 2 + 0.15,
        label,
        color="red",
        fontsize=12,
        ha="center",
        va="center",
    )

ax1.set_title("Your Original Graph", fontsize=14, fontweight="bold")
ax1.axis("off")
ax1.set_xlim(-2.5, 2.5)
ax1.set_ylim(-0.5, 4.5)

line_nodes = {}
num_edges = len(edges)
for idx, (_, _, label) in enumerate(edges):
    angle = 2 * math.pi * idx / num_edges
    line_nodes[label] = (2.0 * math.cos(angle), 2.0 * math.sin(angle))

line_edges = []
for i in range(num_edges):
    for j in range(i + 1, num_edges):
        u1, v1, l1 = edges[i]
        u2, v2, l2 = edges[j]
        if len({u1, v1} & {u2, v2}) > 0:
            line_edges.append((l1, l2))

for u, v in line_edges:
    x1, y1 = line_nodes[u]
    x2, y2 = line_nodes[v]
    ax2.plot([x1, x2], [y1, y2], color="gray", alpha=0.6, zorder=1)

for label, (x, y) in line_nodes.items():
    ax2.plot(x, y, "o", mfc="lightgreen", mec="black", ms=28, zorder=3)
    ax2.text(
        x, y, label, ha="center", va="center", fontsize=10, weight="bold", zorder=4
    )

ax2.set_title("Line Graph of Your Graph", fontsize=14, fontweight="bold")
ax2.axis("off")
ax2.set_xlim(-2.5, 2.5)
ax2.set_ylim(-2.5, 2.5)

plt.tight_layout()
plt.show()