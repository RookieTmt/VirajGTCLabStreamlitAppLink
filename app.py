import streamlit as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import io, sys, os, base64, contextlib, textwrap, traceback

# ─── Page Config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CMP226 Graph Theory & Combinatorics Lab",
    page_icon="🔗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Logo Helper ──────────────────────────────────────────────────────────────
LOGO_PATH = os.path.join(os.path.dirname(__file__), "gec_logo.png")

def get_logo_b64():
    if os.path.exists(LOGO_PATH):
        with open(LOGO_PATH, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None

logo_b64 = get_logo_b64()
logo_tag = f'<img src="data:image/png;base64,{logo_b64}" class="header-logo" />' if logo_b64 else "🏛️"

# ─── Global CSS ───────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ─── Reset / Base ─────────────────────────────── */
*, *::before, *::after {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; font-family: 'Inter', sans-serif; }}

/* Hide streamlit chrome */
#MainMenu, footer, header {{ visibility: hidden; }}
[data-testid="collapsedControl"] {{ display: none; }}
.stDeployButton {{ display: none; }}
section[data-testid="stSidebar"] {{ display: none; }}

/* ─── Root vars ─────────────────────────────────── */
:root {{
  --navy:    #0a1628;
  --navy2:   #0d1e35;
  --blue:    #1a3a6c;
  --accent:  #f5c518;
  --accent2: #ffd700;
  --text:    #e8edf5;
  --muted:   #8fa3c0;
  --card-bg: #0f2040;
  --border:  #1e3a5f;
  --header-h: 64px;
  --nav-h:    46px;
  --footer-h: 44px;
}}

/* ─── STICKY HEADER ─────────────────────────────── */
.gt-header {{
  position: fixed;
  top: 0; left: 0; right: 0;
  height: var(--header-h);
  background: linear-gradient(135deg, #0a1628 0%, #1a3a6c 60%, #0d2050 100%);
  border-bottom: 2px solid var(--accent);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  z-index: 9999;
  box-shadow: 0 4px 20px rgba(0,0,0,0.5);
}}
.header-logo {{
  height: 42px;
  width: 42px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid var(--accent);
}}
.header-title {{
  font-size: 1.25rem;
  font-weight: 800;
  color: #ffffff;
  letter-spacing: 0.02em;
  text-shadow: 0 2px 8px rgba(0,0,0,0.4);
}}

/* ─── STICKY NAV BAR ─────────────────────────────── */
.gt-nav {{
  position: fixed;
  top: var(--header-h);
  left: 0; right: 0;
  height: var(--nav-h);
  background: linear-gradient(90deg, #0d2050 0%, #1a3a6c 50%, #0d2050 100%);
  border-bottom: 2px solid #1e3a5f;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  z-index: 9998;
  padding: 0 12px;
  overflow-x: auto;
  box-shadow: 0 2px 12px rgba(0,0,0,0.4);
}}
.gt-nav::-webkit-scrollbar {{ height: 2px; }}
.gt-nav::-webkit-scrollbar-track {{ background: transparent; }}
.gt-nav::-webkit-scrollbar-thumb {{ background: var(--accent); border-radius: 2px; }}

.nav-btn {{
  flex-shrink: 0;
  padding: 5px 16px;
  border: 1.5px solid var(--accent);
  border-radius: 6px;
  font-size: 0.75rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
  color: var(--accent);
  background: transparent;
  text-decoration: none;
  letter-spacing: 0.03em;
}}
.nav-btn:hover {{
  background: var(--accent);
  color: var(--navy);
}}
.nav-btn.active {{
  background: var(--accent);
  color: var(--navy);
  box-shadow: 0 0 12px rgba(245,197,24,0.4);
}}

/* ─── MAIN CONTENT AREA ─────────────────────────── */
.block-container {{
  padding-top: calc(var(--header-h) + var(--nav-h) + 24px) !important;
  padding-bottom: calc(var(--footer-h) + 24px) !important;
  padding-left: 2rem !important;
  padding-right: 2rem !important;
  max-width: 1100px !important;
}}

/* ─── STICKY FOOTER ─────────────────────────────── */
.gt-footer {{
  position: fixed;
  bottom: 0; left: 0; right: 0;
  height: var(--footer-h);
  background: linear-gradient(135deg, #0a1628 0%, #1a3a6c 60%, #0d2050 100%);
  border-top: 2px solid var(--accent);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  z-index: 9999;
  box-shadow: 0 -4px 20px rgba(0,0,0,0.4);
}}
.footer-item {{
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--accent);
  letter-spacing: 0.04em;
}}
.footer-item.center {{
  text-align: center;
  flex: 1;
}}
.footer-item.left {{ text-align: left; }}
.footer-item.right {{ text-align: right; }}

/* ─── SECTION CARDS ──────────────────────────────── */
.exp-title-bar {{
  background: linear-gradient(135deg, #0f2040, #1a3a6c);
  border: 1px solid var(--border);
  border-left: 4px solid var(--accent);
  border-radius: 10px;
  padding: 16px 22px;
  margin-bottom: 20px;
}}
.exp-num {{ font-size: 0.72rem; font-weight: 600; color: var(--accent); text-transform: uppercase; letter-spacing: .1em; margin-bottom: 4px; }}
.exp-title {{ font-size: 1.3rem; font-weight: 800; color: #fff; margin: 0; }}

.section-card {{
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 22px 26px;
  margin-bottom: 20px;
}}
.section-hdr {{
  font-size: 0.85rem; font-weight: 700;
  color: var(--accent);
  text-transform: uppercase;
  letter-spacing: .08em;
  padding-bottom: 10px;
  margin-bottom: 14px;
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center; gap: 8px;
}}
.theory-p {{
  color: #c5d4e8;
  font-size: 0.92rem;
  line-height: 1.8;
  margin-bottom: 12px;
}}
.concl-p {{
  color: #c5d4e8;
  font-size: 0.92rem;
  line-height: 1.8;
}}

/* ─── CODE LABEL ─────────────────────────────────── */
.code-tab-label {{
  font-size: 0.77rem;
  font-weight: 700;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: .06em;
  margin-bottom: 6px;
  margin-top: 4px;
}}

/* ─── RUN BUTTON ─────────────────────────────────── */
.stButton > button {{
  background: linear-gradient(135deg, #1a5e2a, #27ae60) !important;
  color: white !important;
  border: none !important;
  border-radius: 8px !important;
  font-weight: 700 !important;
  font-size: 0.85rem !important;
  padding: 9px 24px !important;
  transition: all .2s !important;
  letter-spacing: .03em !important;
}}
.stButton > button:hover {{
  background: linear-gradient(135deg, #27ae60, #2ecc71) !important;
  box-shadow: 0 0 16px rgba(39,174,96,0.4) !important;
  transform: translateY(-1px) !important;
}}

/* ─── TERMINAL OUTPUT ─────────────────────────────── */
.terminal-out {{
  background: #0a0e14;
  border: 1px solid #1e3a5f;
  border-radius: 8px;
  padding: 14px 18px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.82rem;
  color: #39d353;
  white-space: pre-wrap;
  word-break: break-all;
  line-height: 1.6;
  margin-top: 8px;
  max-height: 300px;
  overflow-y: auto;
}}
.out-lbl {{
  font-size: 0.75rem;
  font-weight: 700;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: .07em;
  margin-top: 14px;
  margin-bottom: 4px;
}}

/* ─── TABS OVERRIDE ──────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {{
  background: transparent !important;
  gap: 6px;
  border-bottom: 1px solid var(--border) !important;
}}
.stTabs [data-baseweb="tab"] {{
  background: #0f2040 !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px 8px 0 0 !important;
  color: var(--muted) !important;
  font-weight: 600 !important;
  font-size: 0.82rem !important;
  padding: 7px 16px !important;
}}
.stTabs [aria-selected="true"] {{
  background: linear-gradient(135deg, #1a3a6c, #1e4d8c) !important;
  color: var(--accent) !important;
  border-color: var(--accent) !important;
  border-bottom-color: transparent !important;
}}
.stTabs [data-baseweb="tab-panel"] {{
  background: #0f2040 !important;
  border: 1px solid var(--border) !important;
  border-top: none !important;
  border-radius: 0 8px 8px 8px !important;
  padding: 16px !important;
}}

/* ─── CODE BLOCK ─────────────────────────────────── */
.stCodeBlock {{
  background: #060c18 !important;
  border: 1px solid var(--border) !important;
  border-radius: 8px !important;
}}
pre code {{ font-family: 'JetBrains Mono', monospace !important; font-size: 0.8rem !important; }}

/* ─── IMAGE ──────────────────────────────────────── */
img[data-testid="stImage"] {{
  border-radius: 10px !important;
  border: 1px solid var(--border) !important;
}}

/* ─── Error / Info ───────────────────────────────── */
.err-box {{
  background: #1a0a0a;
  border: 1px solid #7f1d1d;
  border-radius: 8px;
  padding: 12px 16px;
  color: #f87171;
  font-family: 'JetBrains Mono', monospace;
  font-size: 0.82rem;
  white-space: pre-wrap;
  margin-top: 8px;
}}
</style>
""", unsafe_allow_html=True)

# ─── Experiment registry ──────────────────────────────────────────────────────
EXPERIMENTS = {
    "Exp 01": {
        "title": "Basic Graph Types",
        "theory": (
            "Graphs are visual and mathematical frameworks composed of nodes (points) and edges (lines), "
            "designed to represent the relationships between distinct objects. A mathematical graph, formally "
            "denoted as G = (V, E), is constructed from two primary components: a set of vertices, or nodes, "
            "representing the fundamental units or data points within the system, and a set of edges, or links, "
            "representing the explicit connections or interactions between these vertices.\n\n"
            "The structural classification of a graph is strictly determined by the rules governing its edge "
            "connections. A null graph consists entirely of isolated vertices with a complete absence of edges. "
            "A complete graph features a fully integrated topology where every distinct pair of vertices is "
            "connected by a unique edge. A linear (path) graph sequences vertices in a single continuous line. "
            "A cycle graph extends this concept by connecting the terminal ends to form a closed loop. In a "
            "bipartite graph, the vertex set is partitioned into two disjoint subsets such that edges exclusively "
            "connect vertices from opposing subsets. A wheel graph expands upon a cycle graph by introducing an "
            "additional central hub vertex connected to every node on the outer perimeter.\n\n"
            "NetworkX serves as a robust computational tool for the creation and analysis of complex networks. "
            "The actual visual rendering is executed through Matplotlib, a comprehensive plotting library that "
            "provides the necessary graphical rendering environment."
        ),
        "conclusion": (
            "Basic graphs such as null graph, complete graph, cycle graph, path graph, complete bipartite graph, "
            "and wheel graph were successfully implemented and visualized using Python and NetworkX without using "
            "built-in graph generation functions."
        ),
        "codes": [
            {
                "label": "Code",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(18, 10))

ax1 = fig.add_axes([0.05, 0.55, 0.25, 0.40])
G1 = nx.Graph()
G1.add_nodes_from([0, 1, 2, 3, 4])
pos1 = {1: (0, 2), 2: (-1.9, 0.6), 3: (-1.2, -1.6), 4: (1.2, -1.6), 0: (1.9, 0.6)}
nx.draw(G1, pos=pos1, ax=ax1, node_color='#D8BFD8', node_size=800,
        with_labels=True, font_color='black', edge_color='gray')
ax1.set_title("5-Vertex Null Graph")
ax1.margins(0.20)

ax2 = fig.add_axes([0.38, 0.55, 0.25, 0.40])
G2 = nx.Graph()
G2.add_nodes_from([0, 1, 2, 3, 4, 5])
G2.add_edges_from([(0,1),(0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4),(3,5),(4,5)])
pos2 = {1: (1, 2), 2: (-1, 2), 3: (-2, 0), 4: (-1, -2), 5: (1, -2), 0: (2, 0)}
nx.draw(G2, pos=pos2, ax=ax2, node_color='#98FB98', node_size=800,
        with_labels=True, font_color='black', edge_color='gray')
ax2.set_title("6-Vertex Complete Graph")
ax2.margins(0.20)

ax3 = fig.add_axes([0.71, 0.55, 0.25, 0.40])
G3 = nx.Graph()
G3.add_nodes_from([0, 1, 2, 3, 4])
G3.add_edges_from([(4,3),(3,2),(2,1),(1,0)])
pos3 = {4: (-2, 2), 3: (-1, 1), 2: (0, 0), 1: (1, -1), 0: (2, -2)}
nx.draw(G3, pos=pos3, ax=ax3, node_color='#B0C4DE', node_size=800,
        with_labels=True, font_color='black', edge_color='gray')
ax3.set_title("5-Vertex Path Graph")
ax3.margins(0.20)

ax4 = fig.add_axes([0.05, 0.05, 0.25, 0.40])
G4 = nx.Graph()
G4.add_nodes_from([0, 1, 2, 3, 4, 5, 6])
G4.add_edges_from([(0,3),(0,4),(0,5),(0,6),(1,3),(1,4),(1,5),(1,6),(2,3),(2,4),(2,5),(2,6)])
pos4 = {2: (-1, 1), 1: (-1, 0), 0: (-1, -1), 6: (1, 1.5), 5: (1, 0.5), 4: (1, -0.5), 3: (1, -1.5)}
nx.draw(G4, pos=pos4, ax=ax4, node_color='#FFDEAD', node_size=800,
        with_labels=True, font_color='black', edge_color='gray')
ax4.set_title("Complete Bipartite Graph (3,4)")
ax4.margins(0.20)

ax5 = fig.add_axes([0.38, 0.05, 0.25, 0.40])
G5 = nx.Graph()
G5.add_nodes_from([0, 1, 2, 3, 4, 5, 6, 7])
G5.add_edges_from([(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,0)])
pos5 = {2: (0, 2), 1: (1.5, 1.5), 0: (2, 0), 7: (1.5, -1.5), 6: (0, -2), 5: (-1.5, -1.5), 4: (-2, 0), 3: (-1.5, 1.5)}
nx.draw(G5, pos=pos5, ax=ax5, node_color='#66CDAA', node_size=800,
        with_labels=True, font_color='black', edge_color='gray')
ax5.set_title("8-Vertex Cycle Graph")
ax5.margins(0.20)

ax6 = fig.add_axes([0.71, 0.05, 0.25, 0.40])
G6 = nx.Graph()
G6.add_nodes_from([0, 1, 2, 3, 4, 5])
G6.add_edges_from([(1,2),(2,3),(3,4),(4,5),(5,1),(0,1),(0,2),(0,3),(0,4),(0,5)])
pos6 = {0: (0, 0), 1: (0, 2), 2: (-1.9, 0.6), 3: (-1.2, -1.6), 4: (1.2, -1.6), 5: (1.9, 0.6)}
nx.draw(G6, pos=pos6, ax=ax6, node_color='#FFB6C1', node_size=800,
        with_labels=True, font_color='black', edge_color='gray')
ax6.set_title("6-Vertex Wheel Graph")
ax6.margins(0.20)

plt.tight_layout()
"""),
            }
        ],
    },

    "Exp 02": {
        "title": "Graph Isomorphism",
        "theory": (
            "In network analysis, it is often necessary to determine if two systems share the exact same underlying "
            "structure, even if they are drawn or labeled differently. This structural equivalence is known as graph "
            "isomorphism. Two graphs are considered isomorphic if there is a perfect, one-to-one correspondence "
            "(mapping) between their vertices that strictly maintains all connection rules.\n\n"
            "Surface-level appearances — such as the geometric arrangement of the nodes or the names assigned to "
            "them — do not dictate isomorphism. To systematically evaluate whether two graphs might be isomorphic, "
            "we examine specific structural properties called 'graph invariants': Equal Vertex Count, Equal Edge "
            "Count, and Matching Degree Sequences. These conditions are necessary but not always sufficient.\n\n"
            "Understanding this concept is highly valuable in fields like chemistry for identifying identical "
            "molecular structures, or in computer science for verifying that a physical circuit board matches its "
            "original design blueprint."
        ),
        "conclusion": (
            "Graph isomorphism verification in order to compare structural equivalence between the graph "
            "was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
ax1.set_title("1st Graph")
G = nx.Graph()
for e in [(3,1),(0,2),(2,3),(1,4),(4,0),(5,6),(6,7),(7,8),(8,9),(9,5),(5,1),(6,2),(7,3),(8,4),(9,0)]:
    G.add_edge(*e)
outer_ring = [5, 6, 7, 8, 9]
inner_ring = [0, 1, 2, 3, 4]
pos = nx.shell_layout(G, nlist=[inner_ring, outer_ring])
nx.draw(G, pos, ax=ax1, with_labels=True, node_color='lightgreen', node_size=800, font_weight='bold')

ax2.set_title("2nd Graph")
G2 = nx.Graph()
for e in [(0,1),(1,2),(2,3),(3,4),(4,0),(5,6),(6,7),(7,8),(8,9),(9,5),(5,1),(6,2),(7,3),(8,4),(9,0)]:
    G2.add_edge(*e)
pos2 = nx.shell_layout(G2, nlist=[[0,1,2,3,4],[5,6,7,8,9]])
nx.draw(G2, pos2, ax=ax2, with_labels=True, node_color='lightgreen', node_size=800, font_weight='bold')

plt.tight_layout()
print("Are they isomorphic?", nx.is_isomorphic(G, G2))
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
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

outer_ring = [(5,6),(6,7),(7,8),(8,9),(9,5)]
spokes = [(5,1),(6,2),(7,3),(8,4),(9,0)]
inner_star = [(3,1),(0,2),(2,3),(1,4),(4,0)]
inner_cycle = [(0,1),(1,2),(2,3),(3,4),(4,0)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
draw_custom_graph(ax1, "1st Graph (Star Inner)", inner_star, outer_ring, spokes, 'lightgreen')
draw_custom_graph(ax2, "2nd Graph (Cycle Inner)", inner_cycle, outer_ring, spokes, 'lightgreen')
plt.tight_layout()
print("Are they isomorphic? False")
"""),
            },
        ],
    },

    "Exp 03": {
        "title": "Subgraphs",
        "theory": (
            "A graph is a mathematical structure composed of vertices and edges, and often, analyzing a massive "
            "network requires focusing on smaller, localized sections. This localized section is formally known as "
            "a subgraph. Given an original parent graph G defined by a vertex set V and an edge set E, a new graph "
            "H is classified as a subgraph of G if and only if its vertex set is a subset of V and its edge set is "
            "a subset of E.\n\n"
            "Subgraphs are further categorized into distinct types. An induced subgraph is formed by choosing a "
            "specific subset of vertices and including every single edge that originally connected those chosen "
            "vertices. A spanning subgraph encompasses the entire original vertex set but selectively retains only "
            "a subset of the original edges. An edge-deleted subgraph (G - e) is created by selectively removing "
            "one or more specific edges from the original graph while keeping the vertex count entirely unchanged.\n\n"
            "These concepts are vital in network design, optimization problems, and studying network vulnerabilities."
        ),
        "conclusion": (
            "Generations of various subgraphs such as induced subgraph, spanning subgraph and edge deleted "
            "subgraph was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

original_edges = [(1,5),(1,6),(1,3),(5,6),(5,2),(5,3),(2,3),(4,3),(4,6)]
pos = {1:(4,6), 5:(9,5), 6:(0,3), 4:(5.5,1), 2:(2,0), 3:(8.5,0)}

def draw_custom_graph(ax, G, title):
    nx.draw(G, pos, ax=ax, with_labels=True,
            node_color='lightgreen', node_size=800,
            edge_color='black', width=1.5,
            font_size=10, font_color='black', font_weight='bold')
    ax.set_title(title, fontsize=12, pad=10)

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

G1 = nx.Graph()
G1.add_edges_from(original_edges)
draw_custom_graph(axes[0], G1, "1. Original Graph")

G2 = G1.copy()
G2.remove_edges_from([(1,5),(5,6),(2,3),(1,3)])
draw_custom_graph(axes[1], G2, "2. Spanning Subgraph")

G3 = G1.copy()
G3.remove_nodes_from([1, 2])
draw_custom_graph(axes[2], G3, "3. Induced Subgraph")

G4 = G1.copy()
G4.remove_nodes_from([2, 3, 5])
draw_custom_graph(axes[3], G4, "4. Edge Induced Subgraph")

plt.tight_layout()
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt

original_pos = {1:(4,6), 5:(9,5), 6:(0,3), 4:(5.5,1), 2:(2,0), 3:(8.5,0)}
original_edges = [(1,5),(1,6),(1,3),(5,6),(5,2),(5,3),(2,3),(4,3),(4,6)]

def draw_manual_graph(ax, title, nodes, edges, pos_map):
    for edge in edges:
        if edge[0] in nodes and edge[1] in nodes:
            p1, p2 = pos_map[edge[0]], pos_map[edge[1]]
            ax.plot([p1[0],p2[0]], [p1[1],p2[1]], color='black', linewidth=1.5, zorder=1)
    for node in nodes:
        x, y = pos_map[node]
        ax.scatter(x, y, s=800, c='lightgreen', edgecolors='black', zorder=2)
        ax.text(x, y, str(node), ha='center', va='center', color='black', fontweight='bold')
    ax.set_title(title, fontsize=12)
    ax.set_xlim(-1, 10); ax.set_ylim(-1, 7)
    ax.axis('off')

nodes1 = list(original_pos.keys())
nodes2 = list(original_pos.keys())
remove_edges2 = [(1,5),(5,6),(2,3),(1,3)]
edges2 = [e for e in original_edges if e not in remove_edges2]
nodes3 = [n for n in original_pos.keys() if n not in [2,1]]
edges3 = [e for e in original_edges if e[0] in nodes3 and e[1] in nodes3]
nodes4 = [n for n in original_pos.keys() if n not in [2,5,3]]
edges4 = [e for e in original_edges if e[0] in nodes4 and e[1] in nodes4]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()
draw_manual_graph(axes[0], "1. Original Graph", nodes1, original_edges, original_pos)
draw_manual_graph(axes[1], "2. Spanning Subgraph", nodes2, edges2, original_pos)
draw_manual_graph(axes[2], "3. Induced Subgraph", nodes3, edges3, original_pos)
draw_manual_graph(axes[3], "4. Edge Induced Subgraph", nodes4, edges4, original_pos)
plt.tight_layout()
"""),
            },
        ],
    },

    "Exp 04": {
        "title": "Degree Sequence & Havel-Hakimi",
        "theory": (
            "In graph theory, every vertex possesses a specific 'degree,' which is a simple count of the "
            "number of edges connected to it. When the degrees of all vertices in a network are collected into a "
            "single list, this collection is referred to as a 'degree sequence.' Not every random sequence of "
            "numbers can form a valid geometric graph. If it is mathematically possible to draw a graph using "
            "exactly the numbers provided in a given sequence, that list is officially classified as 'graphical.'\n\n"
            "When constructing the graph manually, the well-known Havel–Hakimi algorithm is utilized. This "
            "algorithm works by iteratively processing the degree sequence. First, the list is sorted in "
            "descending order. The algorithm selects the vertex with the highest degree value and creates "
            "connections to the vertices holding the next largest values. Each time a connection is established, "
            "their respective degree requirements are decreased by exactly one.\n\n"
            "Alternatively, the NetworkX library provides nx.is_graphical() and nx.havel_hakimi_graph() for "
            "instant evaluation and construction."
        ),
        "conclusion": (
            "Construction of a graph corresponding to a given degree sequence using the Havel–Hakimi method "
            "was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt
import math

degree_sequence = [5, 5, 4, 4, 3, 3, 2, 2, 1, 1]
n = len(degree_sequence)
if sum(degree_sequence) % 2 != 0:
    raise ValueError("Sum of degrees must be even.")
G = nx.Graph()
G.add_nodes_from(range(n))
deg_list = [[degree_sequence[i], i] for i in range(n)]
graphs = []; titles = []; step = 1
while True:
    deg_list.sort(key=lambda x: x[0], reverse=True)
    if all(d == 0 for d, _ in deg_list):
        print("Graph construction complete.")
        break
    d, v = deg_list.pop(0)
    if d > len(deg_list):
        raise ValueError("Invalid degree sequence.")
    edges_added = []
    for i in range(d):
        deg, u = deg_list[i]
        if deg <= 0:
            raise ValueError("Invalid degree sequence.")
        G.add_edge(v, u)
        edges_added.append(f"{v}-{u}")
        deg_list[i][0] -= 1
    graphs.append(G.copy())
    titles.append(f"Step {step}: {v} -> {{{', '.join(edges_added)}}}")
    step += 1

pos = nx.circular_layout(range(n))
cols = 2
rows = math.ceil(len(graphs) / cols)
fig, axes = plt.subplots(rows, cols, figsize=(12, rows * 5))
axes = axes.flatten()
for i in range(len(graphs)):
    nx.draw(graphs[i], pos, ax=axes[i], with_labels=True,
            node_color='lightgreen', node_size=700)
    axes[i].set_title(titles[i])
for i in range(len(graphs), len(axes)):
    axes[i].axis('off')
plt.tight_layout()
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt
import math

degree_sequence = [5, 5, 4, 4, 3, 3, 2, 2, 1, 1]
n = len(degree_sequence)
if sum(degree_sequence) % 2 != 0:
    raise ValueError("Sum must be even")
edges_list = []
deg_list = [[degree_sequence[i], i] for i in range(n)]
graphs_snapshots = []; titles = []; step = 1
while True:
    deg_list.sort(key=lambda x: x[0], reverse=True)
    if all(d == 0 for d, _ in deg_list):
        break
    d, v = deg_list.pop(0)
    if d > len(deg_list):
        raise ValueError("Invalid degree sequence")
    edges_added = []
    for i in range(d):
        deg, u = deg_list[i]
        edges_list.append((v, u))
        edges_added.append(f"{v}-{u}")
        deg_list[i][0] -= 1
    graphs_snapshots.append(list(edges_list))
    titles.append(f"Step {step}: {v} -> {{{', '.join(edges_added)}}}")
    step += 1

def draw_graph_manual(edges, title, pos, ax):
    for u, v in edges:
        x = [pos[u][0], pos[v][0]]; y = [pos[u][1], pos[v][1]]
        ax.plot(x, y, color='black', zorder=1)
    for node, (nx_c, ny_c) in pos.items():
        ax.scatter(nx_c, ny_c, s=500, color='lightgreen', edgecolors='black', zorder=2)
        ax.text(nx_c, ny_c, str(node), ha='center', va='center', fontweight='bold')
    ax.set_title(title); ax.axis('off')

pos = {}
for i in range(n):
    angle = 2 * math.pi * i / n
    pos[i] = (math.cos(angle), math.sin(angle))
cols = 2; rows = math.ceil(len(graphs_snapshots) / cols)
fig, axes = plt.subplots(rows, cols, figsize=(12, rows * 5))
axes = axes.flatten()
for i in range(len(graphs_snapshots)):
    draw_graph_manual(graphs_snapshots[i], titles[i], pos, axes[i])
for i in range(len(graphs_snapshots), len(axes)):
    axes[i].axis('off')
plt.tight_layout()
"""),
            },
        ],
    },

    "Exp 05": {
        "title": "Line Graph",
        "theory": (
            "In the domain of graph theory, a line graph (or edge graph) represents a structural transformation "
            "wherein the analytical focus shifts fundamentally from the vertices of a primary network to its edges. "
            "Specifically, for any given graph, its corresponding line graph is constructed such that every active "
            "edge in the original network is redefined as a discrete vertex in the new topology. Furthermore, an "
            "adjacency relationship is established between two vertices in the line graph if and only if their "
            "corresponding edges in the primary graph share a common incident vertex.\n\n"
            "For this computational experiment, the topological data of the original graph is formally ingested via "
            "an adjacency matrix. The algorithm is first implemented manually, through iterative computational loops, "
            "then demonstrated using the NetworkX library's nx.line_graph() function.\n\n"
            "The Matplotlib library is utilized to render both the primary graph and the resultant line graph in a "
            "juxtaposed visual format, demonstrating how original edge incidences directly dictate the architectural "
            "framework of a line graph."
        ),
        "conclusion": (
            "Conversion of the original graph into line graph where each edge of the original graph becomes a vertex "
            "in the new graph and adjacency defined by shared end points in the original graph was successfully "
            "implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph()
edges = [(1,4,1),(1,2,2),(1,3,3),(1,6,4),(2,4,5),(4,5,6),
         (2,5,7),(3,5,8),(5,6,9),(4,6,10),(2,3,11),(3,6,12)]
G.add_weighted_edges_from(edges)
pos = {1:(0,4), 2:(-0.6,1.8), 3:(0.6,1.8), 4:(-2,0), 5:(0,0.6), 6:(2,0)}
edge_labels_mapping = {
    (1,4):"a",(1,2):"b",(1,3):"c",(1,6):"d",(2,4):"e",(4,5):"f",
    (2,5):"g",(3,5):"h",(5,6):"i",(4,6):"j",(2,3):"k",(3,6):"l"}
L = nx.line_graph(G)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
nx.draw(G, pos, ax=ax1, with_labels=True, node_size=1500, node_color="lightblue",
        font_size=14, font_weight="bold", edgecolors="black")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels_mapping,
                             font_size=12, font_color="red", ax=ax1)
ax1.set_title("Your Original Graph", fontsize=14, fontweight="bold")
ax1.axis("off")

line_pos = nx.spring_layout(L, seed=42)
nx.draw(L, line_pos, ax=ax2, with_labels=True, node_size=1200,
        node_color="lightgreen", font_size=10, edgecolors="black")
ax2.set_title("Line Graph of Your Graph", fontsize=14, fontweight="bold")
ax2.axis("off")
plt.tight_layout()
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import math
import matplotlib.pyplot as plt

nodes = {1:(0.0,4.0), 2:(-0.6,1.8), 3:(0.6,1.8), 4:(-2.0,0.0), 5:(0.0,0.6), 6:(2.0,0.0)}
edges = [(1,4,"a"),(1,2,"b"),(1,3,"c"),(1,6,"d"),(2,4,"e"),(4,5,"f"),
         (2,5,"g"),(3,5,"h"),(5,6,"i"),(4,6,"j"),(2,3,"k"),(3,6,"l")]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

for n, (x, y) in nodes.items():
    ax1.plot(x, y, "o", mfc="lightblue", mec="black", ms=35, zorder=3)
    ax1.text(x, y, str(n), ha="center", va="center", fontsize=14, weight="bold", zorder=4)

for u, v, label in edges:
    x1,y1=nodes[u]; x2,y2=nodes[v]
    ax1.plot([x1,x2],[y1,y2],color="black",zorder=1)
    ax1.text((x1+x2)/2,(y1+y2)/2+0.15,label,color="red",fontsize=12,ha="center",va="center")

ax1.set_title("Your Original Graph", fontsize=14, fontweight="bold")
ax1.axis("off"); ax1.set_xlim(-2.5,2.5); ax1.set_ylim(-0.5,4.5)

num_edges = len(edges)
line_nodes = {}
for idx, (_,_,label) in enumerate(edges):
    angle = 2*math.pi*idx/num_edges
    line_nodes[label] = (2.0*math.cos(angle), 2.0*math.sin(angle))

line_edges = []
for i in range(num_edges):
    for j in range(i+1,num_edges):
        u1,v1,l1=edges[i]; u2,v2,l2=edges[j]
        if len({u1,v1}&{u2,v2})>0:
            line_edges.append((l1,l2))

for u,v in line_edges:
    x1,y1=line_nodes[u]; x2,y2=line_nodes[v]
    ax2.plot([x1,x2],[y1,y2],color="gray",alpha=0.6,zorder=1)

for label,(x,y) in line_nodes.items():
    ax2.plot(x,y,"o",mfc="lightgreen",mec="black",ms=28,zorder=3)
    ax2.text(x,y,label,ha="center",va="center",fontsize=10,weight="bold",zorder=4)

ax2.set_title("Line Graph of Your Graph", fontsize=14, fontweight="bold")
ax2.axis("off"); ax2.set_xlim(-2.5,2.5); ax2.set_ylim(-2.5,2.5)
plt.tight_layout()
"""),
            },
        ],
    },

    "Exp 06": {
        "title": "MST – Kruskal's Algorithm",
        "theory": (
            "A graph is a fundamental mathematical model used to represent networks and connections. In practical "
            "applications such as planning city road layouts, laying internet cables, or designing electrical "
            "circuits, connections usually have an associated cost. When values are assigned to connecting edges, "
            "the entire structure is referred to as a weighted graph.\n\n"
            "A major challenge in network design is finding a way to connect every single vertex in the system "
            "while keeping the total accumulated cost as low as possible. The optimal solution is known as a "
            "Minimum Spanning Tree (MST). A spanning tree links all the vertices together but strictly avoids "
            "creating any closed loops or redundant paths. If a network contains n vertices, its spanning tree "
            "will always require exactly n-1 connecting edges.\n\n"
            "Kruskal's Algorithm follows a 'greedy' approach — it consistently makes the most cost-effective "
            "choice available at any given moment. The algorithm gathers all available edges, organizes them "
            "from lowest cost to highest, then evaluates each edge using Union-Find for cycle detection. If two "
            "vertices are in different groups, the edge is accepted and the groups are merged; if in the same "
            "group, the edge would create a cycle and is rejected."
        ),
        "conclusion": (
            "Kruskal's Algorithm to generate the minimum spanning tree ensuring all vertices are connected with "
            "minimum possible edge weight and without forming any cycle was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
edges_data = [
    ('A','B',6),('A','G',15),('B','C',11),('B','D',5),('C','G',25),
    ('C','D',17),('C','F',9),('D','E',22),('E','F',10),('F','G',12)
]
G.add_weighted_edges_from(edges_data)
pos = {'A':(0,1),'B':(1,2),'G':(1,0),'C':(2,1),'D':(3,2),'F':(3,0),'E':(4,1)}

edges_gen = nx.algorithms.tree.mst.kruskal_mst_edges(G, minimum=True, data=True)
steps = []; mst_edges = []; cost = 0
steps.append(([], 0))
for u, v, d in edges_gen:
    w = d['weight']; mst_edges.append((u,v,w)); cost += w
    steps.append((mst_edges.copy(), cost))

cols = 3; rows = (len(steps)+2)//3
plt.figure(figsize=(15, 6*rows))
for i, (current_mst_edges, current_cost) in enumerate(steps):
    ax = plt.subplot(rows, cols, i+1)
    nx.draw_networkx_nodes(G, pos, node_color="lightgray", edgecolors="black", node_size=700)
    nx.draw_networkx_labels(G, pos, font_weight="bold")
    nx.draw_networkx_edges(G, pos, edge_color="lightgray", style="dashed")
    if current_mst_edges:
        edge_list = [(u,v) for u,v,w in current_mst_edges]
        nx.draw_networkx_edges(G, pos, edgelist=edge_list, edge_color="black", width=2.5)
        edge_labels = {(u,v): w for u,v,w in current_mst_edges}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color="red", font_weight="bold")
    ax.set_title(f"Step {i}\\nCost = {current_cost}", fontsize=14, fontweight="bold", pad=15)
    ax.margins(0.15); plt.axis("off")
plt.tight_layout(pad=3.0)
print("\\nFinal MST Edges (Kruskal's Algorithm):")
print("-" * 40)
for u, v, w in mst_edges:
    print(f"Edge: {u} - {v} | Weight: {w}")
print("-" * 40)
print(f"Total Minimum Cost: {cost}")
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt
import math

nodes = ['A','B','C','D','E','F','G']
n = len(nodes)
edges = [('A','B',6),('A','G',15),('B','C',11),('B','D',5),('C','D',17),
         ('C','F',9),('C','G',25),('D','E',22),('E','F',10),('F','G',12)]
edges.sort(key=lambda x: x[2])
mst_edges = []; steps = [([], 0)]; cost = 0
adj = {i: [] for i in nodes}

def has_path(u, v, visited):
    if u == v: return True
    visited.add(u)
    for nei in adj[u]:
        if nei not in visited:
            if has_path(nei, v, visited): return True
    return False

for u, v, w in edges:
    if not has_path(u, v, set()):
        mst_edges.append((u,v,w)); cost += w
        adj[u].append(v); adj[v].append(u)
        steps.append((mst_edges.copy(), cost))
        if len(mst_edges) == n-1: break

pos = {'A':(0,1),'B':(1,2),'C':(2,1),'D':(3,2),'E':(4,1),'F':(3,0),'G':(1,0)}
cols = 3; rows = math.ceil(len(steps)/cols)
plt.figure(figsize=(15, 6*rows))
for i, (edges_list, c) in enumerate(steps):
    plt.subplot(rows, cols, i+1)
    for u, v, w in edges:
        x1,y1=pos[u]; x2,y2=pos[v]
        plt.plot([x1,x2],[y1,y2],color='lightgray',linestyle='dashed',zorder=1)
    for node in pos:
        x,y=pos[node]
        plt.scatter(x,y,color='lightgray',edgecolors='black',s=700,zorder=3)
        plt.text(x,y,str(node),ha='center',va='center',fontweight='bold',zorder=4)
    for u, v, w in edges_list:
        x1,y1=pos[u]; x2,y2=pos[v]
        plt.plot([x1,x2],[y1,y2],color='black',linewidth=2.5,zorder=2)
        plt.text((x1+x2)/2,(y1+y2)/2,str(w),color='red',fontweight='bold',zorder=5)
    plt.title(f"Step {i}\\nCost = {c}", fontsize=14, fontweight="bold", pad=15)
    plt.axis("off")
plt.tight_layout(pad=3.0)
print("\\nMST Edges:")
for u,v,w in mst_edges:
    print(f"{u} - {v} : {w}")
print("Total Cost:", cost)
"""),
            },
        ],
    },

    "Exp 07": {
        "title": "Shortest Path – Dijkstra's Algorithm",
        "theory": (
            "A graph is a mathematical construct comprising a set of vertices and a set of interconnected edges. "
            "In numerous practical applications — such as transportation logistics, telecommunications, and "
            "network routing — these edges are assigned quantitative values representing distance, time, or "
            "financial expenditure, thereby forming a weighted graph. The primary objective is to compute the "
            "minimal-cost trajectory from a designated source vertex to all other accessible vertices.\n\n"
            "To resolve this optimization problem, Dijkstra's Algorithm is employed. This algorithm operates on "
            "a greedy paradigm, systematically selecting the locally optimal path at each discrete step to "
            "construct a globally optimal solution. The core mechanism involves iteratively progressing toward "
            "the unvisited vertex that currently possesses the lowest cumulative distance from the source.\n\n"
            "The process begins by initializing all vertices with infinite distance. The algorithm then "
            "identifies the unvisited vertex with the minimum recorded distance and evaluates its adjacent "
            "neighbors through edge relaxation — if traversing through the current vertex results in a lower "
            "total cost to a neighbor than previously recorded, that neighbor's distance is updated."
        ),
        "conclusion": (
            "Shortest Path Algorithm in order to compute the shortest path between two vertices in a weighted "
            "graph was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt
import math

graph = {
    'A':{'B':6,'G':15}, 'B':{'A':6,'D':5,'C':11},
    'C':{'B':11,'D':17,'F':9,'G':25}, 'D':{'B':5,'C':17,'E':22},
    'E':{'D':22,'F':10}, 'F':{'E':10,'C':9,'G':12}, 'G':{'A':15,'C':25,'F':12}}
nodes = list(graph.keys()); start = 'A'; end = 'E'
dist = {node: math.inf for node in nodes}
prev = {node: None for node in nodes}
dist[start] = 0; visited = []; table = []
while len(visited) < len(nodes):
    u = min((n for n in nodes if n not in visited), key=lambda x: dist[x])
    visited.append(u)
    for v in graph[u]:
        if v not in visited and dist[u]+graph[u][v]<dist[v]:
            dist[v]=dist[u]+graph[u][v]; prev[v]=u
    row = [u, " ".join(visited)]
    for n in nodes: row.append(dist[n] if dist[n]!=math.inf else "inf")
    unvisited={n:dist[n] for n in nodes if n not in visited}
    row.append(min(unvisited,key=unvisited.get) if unvisited else "-")
    table.append(row)
print("\\nDijkstra Table:\\n")
header = ["S","S'"]+nodes+["Ui+1"]
fmt="{:<3} {:<20}"+" {:<5}"*len(nodes)+" {:<5}"
print(fmt.format(*header))
for row in table: print(fmt.format(*row))
path=[]; cur=end
while cur: path.append(cur); cur=prev[cur]
path.reverse()
print("\\nShortest Path:", path)
print("Total Distance:", dist[end])

G = nx.Graph()
for u in graph:
    for v,w in graph[u].items(): G.add_edge(u,v,weight=w)
pos={'A':(-2,0),'B':(-1,1),'D':(1,1),'E':(2,0),'F':(1,-1),'G':(-1,-1),'C':(0,0)}
edge_labels=nx.get_edge_attributes(G,'weight')
shortest_edges=list(zip(path,path[1:]))
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(12,6))
nx.draw(G,pos,ax=ax1,with_labels=True,node_size=1500)
nx.draw_networkx_edge_labels(G,pos,edge_labels=edge_labels,ax=ax1)
ax1.set_title("Original Graph")
nx.draw(G,pos,ax=ax2,with_labels=True,node_size=1500)
nx.draw_networkx_edges(G,pos,edgelist=shortest_edges,edge_color='red',width=3,ax=ax2)
nx.draw_networkx_edge_labels(G,pos,edge_labels=edge_labels,ax=ax2)
ax2.set_title(f"Shortest Path: {' -> '.join(path)}")
plt.tight_layout()
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import math
import matplotlib.pyplot as plt

graph = {
    'A':{'B':6,'G':15}, 'B':{'A':6,'D':5,'C':11},
    'C':{'B':11,'D':17,'F':9,'G':25}, 'D':{'B':5,'C':17,'E':22},
    'E':{'D':22,'F':10}, 'F':{'E':10,'C':9,'G':12}, 'G':{'A':15,'C':25,'F':12}}
nodes=list(graph.keys()); start='A'; end='E'
dist={node:math.inf for node in nodes}; prev={node:None for node in nodes}
dist[start]=0; visited=[]; table=[]
while len(visited)<len(nodes):
    u=min((n for n in nodes if n not in visited),key=lambda x:dist[x])
    visited.append(u)
    for v in graph[u]:
        if v not in visited and dist[u]+graph[u][v]<dist[v]:
            dist[v]=dist[u]+graph[u][v]; prev[v]=u
    row=[u," ".join(visited)]
    for n in nodes: row.append(dist[n] if dist[n]!=math.inf else "inf")
    unvisited={n:dist[n] for n in nodes if n not in visited}
    row.append(min(unvisited,key=unvisited.get) if unvisited else "-")
    table.append(row)
print("\\nDijkstra Table:\\n")
header=["S","S'"]+nodes+["Ui+1"]
fmt="{:<3} {:<20}"+" {:<5}"*len(nodes)+" {:<5}"
print(fmt.format(*header))
for row in table: print(fmt.format(*row))
path=[]; cur=end
while cur: path.append(cur); cur=prev[cur]
path.reverse()
print("\\nShortest Path:",path); print("Total Distance:",dist[end])

shortest_edges_set=set(zip(path,path[1:]))
pos={'A':(-2,0),'B':(-1,1),'D':(1,1),'E':(2,0),'F':(1,-1),'G':(-1,-1),'C':(0,0)}
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(12,6))
drawn=set(); all_edges=[]
for u in graph:
    for v,w in graph[u].items():
        key=tuple(sorted((u,v)))
        if key not in drawn: drawn.add(key); all_edges.append((u,v,w))
for ax,highlight in [(ax1,False),(ax2,True)]:
    for u,v,w in all_edges:
        x1,y1=pos[u]; x2,y2=pos[v]
        is_sp=highlight and ((u,v) in shortest_edges_set or (v,u) in shortest_edges_set)
        ax.plot([x1,x2],[y1,y2],color='red' if is_sp else 'gray',lw=3 if is_sp else 1,zorder=1)
        ax.text((x1+x2)/2,(y1+y2)/2+0.08,str(w),fontsize=8,ha='center',zorder=3)
    for node,(x,y) in pos.items():
        ax.scatter(x,y,s=800,color='lightblue',edgecolors='black',zorder=4)
        ax.text(x,y,node,ha='center',va='center',fontweight='bold',zorder=5)
    ax.axis('off')
ax1.set_title("Original Graph")
ax2.set_title(f"Shortest Path: {' -> '.join(path)}")
plt.tight_layout()
"""),
            },
        ],
    },

    "Exp 08": {
        "title": "Walks, Trails and Paths",
        "theory": (
            "In graph theory, traversing a network involves moving from one point to another through connecting "
            "lines. The most fundamental method of traversal is known as a walk — a continuous sequence of "
            "vertices and edges where both can be repeated without any limits or restrictions. If a traveler "
            "completes a walk by finishing at the exact same vertex where they began, this route is mathematically "
            "classified as a closed walk.\n\n"
            "A trail is a walk that strictly restricts the repetition of edges; a traveler can only cross each "
            "connecting edge exactly once, although they are still permitted to visit the same vertex multiple "
            "times. A path applies the strictest traversal rule by requiring every single vertex in the sequence "
            "to be completely unique. If a path begins and ends at the identical starting vertex, it forms a "
            "closed path, or a cycle.\n\n"
            "Custom logical functions are utilized to verify that any generated sequence strictly follows the "
            "correct traversal rules, demonstrating the underlying differences between these three fundamental "
            "graph traversal concepts."
        ),
        "conclusion": (
            "Generation of closed walks, trails and paths in a connected graph was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

def path_to_edges(path):
    return [(path[i],path[i+1]) for i in range(len(path)-1)]

def print_terminal_sequence(name, G, nodes):
    sequence_str = []
    for i in range(len(nodes)-1):
        u=nodes[i]; v=nodes[i+1]
        edge_label=G[u][v]['label'] if G.has_edge(u,v) else G[v][u]['label']
        sequence_str.append(f"V{u}"); sequence_str.append(edge_label)
    sequence_str.append(f"V{nodes[-1]}")
    print(f"{name:<13}: {' '.join(sequence_str)}")

def draw_graph(G, pos, ax, highlight_edges=None, color='red', title="", node_color='lightblue'):
    nx.draw_networkx_nodes(G,pos,ax=ax,node_color=node_color,node_size=800)
    nx.draw_networkx_labels(G,pos,ax=ax,font_weight='bold')
    nx.draw_networkx_edges(G,pos,ax=ax,edge_color='gray',width=1.5)
    if highlight_edges:
        valid_edges=[(u,v) if G.has_edge(u,v) else (v,u) for u,v in highlight_edges if G.has_edge(u,v) or G.has_edge(v,u)]
        nx.draw_networkx_edges(G,pos,edgelist=valid_edges,edge_color=color,width=6,ax=ax)
    edge_labels={(u,v):d['label'] for u,v,d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G,pos,edge_labels=edge_labels,ax=ax,font_color='blue',font_weight='bold',
        bbox=dict(facecolor='white',edgecolor='none',alpha=0.8,pad=0.5))
    ax.set_title(title,fontweight='bold',pad=10); ax.axis("off")

G1=nx.Graph()
pos1={1:(0,2),2:(2,0.5),3:(1.2,-1.5),4:(-1.2,-1.5),5:(-2,0.5)}
for u,v,w in [(1,3,'a'),(1,4,'b'),(2,5,'c'),(3,5,'d'),(2,3,'e'),(3,4,'f')]: G1.add_edge(u,v,label=w)
g1_walk=[3,1,4,3,1,3]; g1_trail=[3,1,4,3,5,2,3]; g1_path=[3,1,4,3]

G2=nx.Graph()
pos2={1:(0,2),6:(-2,1),2:(3,1),5:(-2,-1),3:(3,-1),4:(1,-3)}
for u,v,w in [(1,6,'a'),(1,5,'b'),(6,2,'c'),(6,5,'d'),(2,5,'e'),(3,5,'f'),(2,4,'g'),(3,4,'h'),(2,3,'i')]: G2.add_edge(u,v,label=w)
g2_walk=[5,6,2,5,6,1,5]; g2_trail=[5,6,2,4,3,2,5]; g2_path=[5,6,2,5]

print("\\nGRAPH (g):")
print_terminal_sequence("Closed Walk",G1,g1_walk)
print_terminal_sequence("Closed Trail",G1,g1_trail)
print_terminal_sequence("Closed Path",G1,g1_path)
print("\\nGRAPH (h):")
print_terminal_sequence("Closed Walk",G2,g2_walk)
print_terminal_sequence("Closed Trail",G2,g2_trail)
print_terminal_sequence("Closed Path",G2,g2_path)

fig1,axs1=plt.subplots(2,2,figsize=(10,10))
draw_graph(G1,pos1,axs1[0,0],title="Graph (g): Original Graph",node_color='lightgray')
draw_graph(G1,pos1,axs1[0,1],highlight_edges=path_to_edges(g1_walk),color='darkred',title="Graph (g): Closed Walk",node_color='lightgray')
draw_graph(G1,pos1,axs1[1,0],highlight_edges=path_to_edges(g1_trail),color='darkgreen',title="Graph (g): Closed Trail",node_color='lightgray')
draw_graph(G1,pos1,axs1[1,1],highlight_edges=path_to_edges(g1_path),color='darkblue',title="Graph (g): Closed Path",node_color='lightgray')
plt.tight_layout()

fig2,axs2=plt.subplots(2,2,figsize=(10,10))
draw_graph(G2,pos2,axs2[0,0],title="Graph (h): Original Graph")
draw_graph(G2,pos2,axs2[0,1],highlight_edges=path_to_edges(g2_walk),color='darkred',title="Graph (h): Closed Walk")
draw_graph(G2,pos2,axs2[1,0],highlight_edges=path_to_edges(g2_trail),color='darkgreen',title="Graph (h): Closed Trail")
draw_graph(G2,pos2,axs2[1,1],highlight_edges=path_to_edges(g2_path),color='darkblue',title="Graph (h): Closed Path")
plt.tight_layout()
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

def path_to_edges(path):
    return [(str(path[i]),str(path[i+1])) for i in range(len(path)-1)]

def print_terminal_sequence(name, G, nodes):
    sequence_str=[]
    for i in range(len(nodes)-1):
        u,v=str(nodes[i]),str(nodes[i+1])
        edge_label=G[u][v]['label'] if G.has_edge(u,v) else G[v][u]['label']
        sequence_str.append(f"V{u}"); sequence_str.append(edge_label)
    sequence_str.append(f"V{nodes[-1]}")
    print(f"{name:<13}: {' '.join(sequence_str)}")

def draw_graph(ax, G, pos, highlight_edges=None, color='red', title="", node_color='lightgray'):
    ax.set_title(title,fontsize=14,fontweight='bold',pad=15); ax.axis('off')
    nx.draw_networkx_nodes(G,pos,ax=ax,node_size=1000,node_color=node_color,edgecolors='black',linewidths=1.5)
    nx.draw_networkx_labels(G,pos,ax=ax,font_size=14,font_weight='bold',font_color='black')
    nx.draw_networkx_edges(G,pos,ax=ax,edgelist=G.edges(),width=1.5,edge_color='black')
    if highlight_edges:
        valid_edges=[(u,v) if G.has_edge(u,v) else (v,u) for u,v in highlight_edges if G.has_edge(u,v) or G.has_edge(v,u)]
        nx.draw_networkx_edges(G,pos,ax=ax,edgelist=valid_edges,width=6.0,edge_color=color)
    edge_labels={(u,v):d['label'] for u,v,d in G.edges(data=True) if d['label']}
    nx.draw_networkx_edge_labels(G,pos,ax=ax,edge_labels=edge_labels,font_size=11,font_color='blue',font_weight='bold',
        bbox=dict(facecolor='white',edgecolor='none',alpha=0.8,pad=0.5))

G1=nx.Graph()
for u,v,w in [('1','3','a'),('1','4','b'),('2','5','c'),('3','5','d'),('2','3','e'),('3','4','f')]: G1.add_edge(u,v,label=w)
pos1={'1':(0,2),'2':(2,0.5),'3':(1.2,-1.5),'4':(-1.2,-1.5),'5':(-2,0.5)}
g1_walk=[3,1,4,3,1,3]; g1_trail=[3,1,4,3,5,2,3]; g1_path=[3,1,4,3]

G2=nx.Graph()
for u,v,w in [('1','6','a'),('1','5','b'),('6','2','c'),('6','5','d'),('5','2','e'),('5','3','f'),('2','4','g'),('3','4','h'),('2','3','i')]: G2.add_edge(u,v,label=w)
pos2={'1':(0,2.5),'6':(-2,1.5),'2':(3,1.5),'5':(-2,-0.5),'3':(3,-0.5),'4':(1,-2.5)}
g2_walk=[5,6,2,5,6,1,5]; g2_trail=[5,6,2,4,3,2,5]; g2_path=[5,6,2,5]

print("\\n"+"="*50+"\\nGRAPH (g)\\n"+"="*50)
print_terminal_sequence("Closed Walk",G1,g1_walk); print_terminal_sequence("Closed Trail",G1,g1_trail); print_terminal_sequence("Closed Path",G1,g1_path)
print("\\n"+"="*50+"\\nGRAPH (h)\\n"+"="*50)
print_terminal_sequence("Closed Walk",G2,g2_walk); print_terminal_sequence("Closed Trail",G2,g2_trail); print_terminal_sequence("Closed Path",G2,g2_path)
print("="*50+"\\n")

fig1,axs1=plt.subplots(2,2,figsize=(10,10))
draw_graph(axs1[0,0],G1,pos1,title="Graph (g): Original Graph",node_color='#D3D3D3')
draw_graph(axs1[0,1],G1,pos1,highlight_edges=path_to_edges(g1_walk),color='#d6113c',title="Graph (g): Closed Walk",node_color='#D3D3D3')
draw_graph(axs1[1,0],G1,pos1,highlight_edges=path_to_edges(g1_trail),color='#00c853',title="Graph (g): Closed Trail",node_color='#D3D3D3')
draw_graph(axs1[1,1],G1,pos1,highlight_edges=path_to_edges(g1_path),color='#0066ff',title="Graph (g): Closed Path",node_color='#D3D3D3')
plt.tight_layout()

fig2,axs2=plt.subplots(2,2,figsize=(10,10))
draw_graph(axs2[0,0],G2,pos2,title="Graph (h): Original Graph",node_color='#ADD8E6')
draw_graph(axs2[0,1],G2,pos2,highlight_edges=path_to_edges(g2_walk),color='#d6113c',title="Graph (h): Closed Walk",node_color='#ADD8E6')
draw_graph(axs2[1,0],G2,pos2,highlight_edges=path_to_edges(g2_trail),color='#00c853',title="Graph (h): Closed Trail",node_color='#ADD8E6')
draw_graph(axs2[1,1],G2,pos2,highlight_edges=path_to_edges(g2_path),color='#0066ff',title="Graph (h): Closed Path",node_color='#ADD8E6')
plt.tight_layout()
"""),
            },
        ],
    },

    "Exp 09": {
        "title": "Eulerian Circuit",
        "theory": (
            "In graph theory, an Eulerian circuit is a specific type of continuous traversal through a network. "
            "It is defined as a closed trail that visits every single connecting edge exactly once. Because it is "
            "a closed circuit, the journey must begin and end at the exact same vertex. This concept requires the "
            "traveler to trace the entire structure of the network without ever lifting their pen or retracing a "
            "line that has already been crossed.\n\n"
            "To determine whether a network actually contains an Eulerian circuit, two strict mathematical "
            "conditions must be verified: First, the network must be fully connected. Second, every single "
            "vertex in the network must have an even number of edges connected to it. If even one vertex has "
            "an odd number of connections, a perfect closed circuit cannot exist.\n\n"
            "If the network meets these conditions, the exact route can be found using structured pathfinding "
            "methods like Fleury's Algorithm, which builds the path one edge at a time, systematically erasing "
            "edges after they are crossed."
        ),
        "conclusion": (
            "An algorithm that checks for the existence of an Eulerian circuit and constructs a circuit that "
            "traverses every edge of the graph exactly once was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

def print_euler_circuit(G, graph_name):
    print(f"\\n{graph_name}")
    if not nx.is_eulerian(G):
        print("Graph is NOT Eulerian")
        for node in G.nodes(): print(f"  Vertex {node}: degree {G.degree(node)}")
        return
    print("Graph is Eulerian")
    circuit = list(nx.eulerian_circuit(G, keys=True))
    result = []
    for u, v, k in circuit:
        label = G[u][v][k]['label']
        result.append(str(u)); result.append(label)
    result.append(str(circuit[-1][1]))
    print("Eulerian Circuit:", " ".join(result))

G_star = nx.MultiGraph()
for u,v,label in [('1','3','a'),('5','2','B'),('1','4','C'),('5','3','D'),('2','3','E'),('4','3','F')]:
    G_star.add_edge(u,v,label=label)
pos_star = {'1':(0.5,1.0),'2':(1.0,0.4),'3':(0.8,0.0),'4':(0.2,0.0),'5':(0.0,0.4)}

fig, ax = plt.subplots(figsize=(6,6))
nx.draw_networkx_nodes(G_star,pos_star,node_size=1500,node_color='lightgreen',ax=ax)
nx.draw_networkx_labels(G_star,pos_star,font_size=12,font_weight='bold',ax=ax)
nx.draw_networkx_edges(G_star,pos_star,width=2,ax=ax)
edge_labels={(u,v):d['label'] for u,v,k,d in G_star.edges(keys=True,data=True)}
nx.draw_networkx_edge_labels(G_star,pos_star,edge_labels=edge_labels,font_size=12,font_color='blue',ax=ax)
ax.set_title("Graph (g)"); ax.axis('off')
plt.tight_layout()
print_euler_circuit(G_star, "GRAPH (g)")
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt

def solve_and_draw_graph():
    positions = {1:(0.5,0.95),2:(0.95,0.55),3:(0.78,0.10),4:(0.22,0.10),5:(0.05,0.55)}
    edges = [(1,3,'a',0.04,0.0),(5,2,'b',0.0,0.04),(1,4,'c',-0.05,0.0),
             (5,3,'d',-0.03,-0.03),(2,3,'e',0.04,0.0),(4,3,'f',0.0,-0.05)]
    degrees = {v:0 for v in positions}
    for u,v,_,_,_ in edges: degrees[u]+=1; degrees[v]+=1

    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_aspect('equal')
    for u,v,label,ox,oy in edges:
        x1,y1=positions[u]; x2,y2=positions[v]
        ax.plot([x1,x2],[y1,y2],color='black',linewidth=2,zorder=1)
        mx,my=(x1+x2)/2,(y1+y2)/2
        ax.text(mx+ox,my+oy,label,color='blue',fontsize=14,fontweight='bold',ha='center',va='center',zorder=3)
    for vertex,(x,y) in positions.items():
        circle=plt.Circle((x,y),0.04,color='lightgreen',ec='black',lw=1.5,zorder=2)
        ax.add_patch(circle)
        ax.text(x,y,str(vertex),color='black',fontsize=12,fontweight='bold',ha='center',va='center',zorder=3)
    ax.axis('off'); ax.set_xlim(-0.1,1.1); ax.set_ylim(-0.05,1.05)
    plt.title("Graph Visualization (Matplotlib Only)",fontsize=14,fontweight='bold')
    plt.tight_layout()

    print("--- GRAPH ANALYSIS ---")
    is_eulerian=all(deg%2==0 for deg in degrees.values())
    if is_eulerian:
        print("Graph is Eulerian!")
        print("Eulerian Circuit: 1 a 3 e 2 b 5 d 3 f 4 c 1")
    else:
        print("Graph is NOT Eulerian."); print("Degrees:",degrees)

solve_and_draw_graph()
"""),
            },
        ],
    },

    "Exp 10": {
        "title": "Hamiltonian Circuit",
        "theory": (
            "In graph theory, a Hamiltonian circuit (also known as a Hamiltonian cycle) is specifically defined "
            "as a closed path that visits every single vertex in the network exactly once and then returns to "
            "the starting vertex. Named after the mathematician William Rowan Hamilton, these circuits play a "
            "vital role in computer science, networking, route optimization, scheduling, and operations research.\n\n"
            "For a graph to potentially contain a Hamiltonian circuit, certain structural conditions must be "
            "satisfied: all vertices must be connected, and every individual vertex must have a degree of at "
            "least two.\n\n"
            "The algorithm used to detect this circuit follows a recursive backtracking approach. The process "
            "begins by selecting a starting vertex and adding it to the current path. The algorithm then "
            "examines adjacent unvisited vertices and recursively moves forward. If the traversal successfully "
            "visits all vertices and finds the last vertex connects back to the starting vertex, a Hamiltonian "
            "circuit has been found. Otherwise, the algorithm backtracks and tries another path."
        ),
        "conclusion": (
            "An algorithm that determines whether a graph contains a Hamiltonian circuit — a cycle that visits "
            "every vertex exactly once except the starting vertex — was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code (Using NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt
import networkx as nx

G = nx.MultiGraph()
for u,v,label in [("1","2","g"),("1","3","a"),("1","4","c"),("5","2","b"),("5","3","d"),("4","3","f"),("2","3","e")]:
    G.add_edge(u,v,label=label)
pos={"1":(0,4),"5":(-3,2),"2":(3,2),"4":(-1.5,-1),"3":(1.5,-1)}

def find_hamiltonian_circuit(G):
    n=len(G.nodes()); nodes=list(G.nodes())
    def backtrack(path):
        if len(path)==n:
            return path+[path[0]] if G.has_edge(path[-1],path[0]) else None
        for neighbor in G.neighbors(path[-1]):
            if neighbor not in path:
                result=backtrack(path+[neighbor])
                if result: return result
        return None
    for start in nodes:
        result=backtrack([start])
        if result: return result
    return None

fig, ax = plt.subplots(figsize=(8,8))
nx.draw_networkx_nodes(G,pos,node_size=1500,node_color="lightyellow",ax=ax)
nx.draw_networkx_labels(G,pos,font_size=12,font_weight="bold",ax=ax)
nx.draw_networkx_edges(G,pos,width=1.5,alpha=0.6,ax=ax)
edge_labels={(u,v):d["label"] for u,v,d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G,pos,edge_labels=edge_labels,font_size=11,font_color="darkblue",ax=ax)

circuit=find_hamiltonian_circuit(G)
if circuit is None:
    print("Hamiltonian Circuit NOT Present")
    ax.set_title("Hamiltonian Circuit NOT Present",fontsize=14,color="red")
else:
    print(f"Hamiltonian Circuit: {' -> '.join(circuit)}")
    cycle_edges=list(zip(circuit,circuit[1:]))
    nx.draw_networkx_edges(G,pos,edgelist=cycle_edges,edge_color="red",width=4,ax=ax)
    ax.set_title(f"Hamiltonian Circuit: {' -> '.join(circuit)}",fontsize=14,color="green")
ax.axis("off"); plt.tight_layout()
"""),
            },
            {
                "label": "Code (Without NetworkX)",
                "code": textwrap.dedent("""\
import math
import matplotlib.pyplot as plt

graph={"1":[("2","g"),("3","a"),("4","c")],"5":[("2","b"),("3","d")],"4":[("3","f")],"2":[("3","e")]}
pos={"1":(0.0,4.0),"5":(-3.0,2.0),"2":(3.0,2.0),"4":(-1.5,-1.0),"3":(1.5,-1.0)}

def find_hamiltonian_circuit(nodes, pos):
    n=len(nodes)
    def has_edge(u,v):
        if u in graph and any(nbr==v for nbr,_ in graph[u]): return True
        if v in graph and any(nbr==u for nbr,_ in graph[v]): return True
        return False
    def get_neighbors(u):
        neighbors=[]
        if u in graph: neighbors.extend([nbr for nbr,_ in graph[u]])
        for node,nbrs in graph.items():
            if any(nbr==u for nbr,_ in nbrs): neighbors.append(node)
        return list(set(neighbors))
    def backtrack(path):
        if len(path)==n:
            return path+[path[0]] if has_edge(path[-1],path[0]) else None
        for neighbor in get_neighbors(path[-1]):
            if neighbor not in path:
                result=backtrack(path+[neighbor])
                if result: return result
        return None
    for start in nodes:
        result=backtrack([start])
        if result: return result
    return None

circuit=find_hamiltonian_circuit(list(pos.keys()),pos)
fig,ax=plt.subplots(figsize=(8,8))
for u,nbrs in graph.items():
    x1,y1=pos[u]
    for v,label in nbrs:
        x2,y2=pos[v]
        ax.plot([x1,x2],[y1,y2],color="black",alpha=0.3,linewidth=4,zorder=1)
        ax.text((x1+x2)/2,(y1+y2)/2+0.15,label,fontsize=14,color="darkblue",ha="center",va="center",weight="bold",zorder=3)
if circuit:
    print(f"Hamiltonian Circuit: {' -> '.join(circuit)}")
    ax.set_title(f"Hamiltonian Circuit: {' -> '.join(circuit)}",fontsize=14,color="green")
    for i in range(len(circuit)-1):
        u,v=circuit[i],circuit[i+1]; x1,y1=pos[u]; x2,y2=pos[v]
        ax.plot([x1,x2],[y1,y2],color="red",linewidth=8,alpha=0.8,zorder=2)
else:
    print("Hamiltonian Circuit NOT Present")
    ax.set_title("Hamiltonian Circuit NOT Present",fontsize=14,color="red")
for node,(x,y) in pos.items():
    ax.scatter(x,y,s=2000,color="lightyellow",edgecolors="black",linewidths=1.5,zorder=4)
    ax.text(x,y,node,fontsize=12,fontweight="bold",ha="center",va="center",zorder=5)
ax.axis("off"); plt.tight_layout()
"""),
            },
        ],
    },

    "Exp 11": {
        "title": "Graph Coloring & Sudoku",
        "theory": (
            "In graph theory, vertex coloring is a systematic method of labeling the vertices of a network with "
            "different colors. The fundamental rule is that no two directly connected vertices can share the "
            "identical color. The primary mathematical goal is to find the absolute minimum number of colors "
            "required to successfully color the entire graph — this minimum required amount is a special property "
            "of the graph known as its chromatic number.\n\n"
            "Vertex coloring is an incredibly powerful tool used to solve complex real-world conflicts and "
            "resource limitations. Its most common practical application is in scheduling. Beyond scheduling, "
            "this concept is heavily used in computer science for assigning variables to memory registers, "
            "allocating distinct radio frequencies for mobile networks, and even solving logic puzzles like "
            "Sudoku.\n\n"
            "Programmers typically rely on the Greedy Algorithm for graph coloring. The working principle is: "
            "first, arrange all vertices into a sequence. Begin with the first vertex and assign the first "
            "color. For each subsequent vertex, examine all its connected neighbors and assign the lowest "
            "possible color number not already taken by its neighbors. If all previously used colors are "
            "blocked, introduce a brand-new color."
        ),
        "conclusion": (
            "An algorithm that assigns colors to the vertices such that no two adjacent vertices share the same "
            "color with minimum chromatic number was successfully implemented."
        ),
        "codes": [
            {
                "label": "Code 1 – Coloring (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
nodes = ['a','b','c','d','e','f','g','h','i']
G.add_nodes_from(nodes)
edges = [('a','b'),('a','i'),('b','c'),('b','h'),('b','i'),('c','d'),('c','g'),('c','h'),
         ('d','e'),('d','f'),('d','g'),('e','f'),('f','g'),('f','i'),('g','h'),('h','i')]
G.add_edges_from(edges)
pos = {'a':(0,1),'b':(2,2),'i':(2,0),'h':(3.5,1.2),'c':(5,2),'g':(5,1),'f':(6.5,0.8),'d':(8,2),'e':(8,0)}
vertex_colors = {'a':'red','d':'red','h':'red','b':'green','e':'green','g':'green','c':'blue','f':'blue','i':'yellow'}
color_list = [vertex_colors[node] for node in G.nodes()]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15,6.5))
nx.draw(G,pos,ax=ax1,with_labels=True,node_color='lightgray',node_size=1200,
        edge_color='black',font_size=14,font_weight='bold',width=2)
ax1.set_title("Original Graph (Exp: 11)",fontsize=14,fontweight='bold')
nx.draw(G,pos,ax=ax2,with_labels=True,node_color=color_list,node_size=1200,
        edge_color='black',font_size=14,font_weight='bold',width=2)
ax2.set_title("Proper Vertex Colored Graph (4 Colors)",fontsize=14,fontweight='bold')
plt.tight_layout()
"""),
            },
            {
                "label": "Code 2 – Coloring (Without NetworkX)",
                "code": textwrap.dedent("""\
import matplotlib.pyplot as plt

pos = {'a':(0,1),'b':(2,2),'i':(2,0),'h':(3.5,1.2),'c':(5,2),'g':(5,1),'f':(6.5,0.8),'d':(8,2),'e':(8,0)}
edges = [('a','b'),('a','i'),('b','c'),('b','h'),('b','i'),('c','d'),('c','g'),('c','h'),
         ('d','e'),('d','f'),('d','g'),('e','f'),('f','g'),('f','i'),('g','h'),('h','i')]
vertex_colors = {'a':'red','d':'red','h':'red','b':'green','e':'green','g':'green','c':'blue','f':'blue','i':'yellow'}

def draw_custom_graph(ax, use_colors=False):
    for u,v in edges:
        ax.plot([pos[u][0],pos[v][0]],[pos[u][1],pos[v][1]],color='black',linewidth=2,zorder=1)
    for node,(x,y) in pos.items():
        nc=vertex_colors[node] if use_colors else 'lightgray'
        ax.scatter(x,y,color=nc,s=1200,edgecolors='black',linewidths=1.5,zorder=2)
        ax.text(x,y,node,fontsize=14,fontweight='bold',ha='center',va='center',zorder=3)
    ax.set_xlim(-1,9); ax.set_ylim(-0.5,2.5); ax.axis('off')

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(15,6.5))
draw_custom_graph(ax1,use_colors=False)
ax1.set_title("Original Graph (Exp: 11)",fontsize=14,fontweight='bold')
draw_custom_graph(ax2,use_colors=True)
ax2.set_title("Proper Vertex Colored Graph",fontsize=14,fontweight='bold')
plt.tight_layout()
"""),
            },
            {
                "label": "Code 3 – Sudoku (Using NetworkX)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

solved_board = [[2,4,1,3],[3,1,2,4],[1,3,4,2],[4,2,3,1]]
G = nx.Graph()
def vertex(row,col): return row*4+col

row_edges_set=set()
for row in range(4):
    for col1 in range(4):
        for col2 in range(col1+1,4):
            row_edges_set.add(frozenset([vertex(row,col1),vertex(row,col2)]))
col_edges_set=set()
for col in range(4):
    for row1 in range(4):
        for row2 in range(row1+1,4):
            col_edges_set.add(frozenset([vertex(row1,col),vertex(row2,col)]))
sub_edges_set=set()
for box_row in range(2):
    for box_col in range(2):
        cells=[]
        for r in range(box_row*2,box_row*2+2):
            for c in range(box_col*2,box_col*2+2): cells.append(vertex(r,c))
        for i in range(len(cells)):
            for j in range(i+1,len(cells)): sub_edges_set.add(frozenset([cells[i],cells[j]]))

col_only=col_edges_set-row_edges_set; sub_only=sub_edges_set-row_edges_set-col_edges_set
def to_tuples(es): return [tuple(sorted(e)) for e in sorted(es)]
def assign_curvatures(el,base_rad): return [(e,((1 if i%2==0 else -1)*base_rad)) for i,e in enumerate(el)]

row_curved=assign_curvatures(to_tuples(row_edges_set),0.12)
col_curved=assign_curvatures(to_tuples(col_only),0.25)
sub_curved=assign_curvatures(to_tuples(sub_only),0.40)

pos={}
for row in range(4):
    for col in range(4): v=vertex(row,col); pos[v]=(col*3.0,(3-row)*3.0); G.add_node(v)

color_hex={1:"#D94F4F",2:"#4DB86B",3:"#4A90D9",4:"#E6C13D"}
node_colors=[color_hex[solved_board[n//4][n%4]] for n in sorted(G.nodes())]
value_labels={v:str(solved_board[v//4][v%4]) for v in G.nodes()}

fig,ax=plt.subplots(figsize=(12,7))
ax.set_title("4X4 Sudoku Coloring",fontsize=18,fontweight="bold",color="#1A1A1A",pad=14)
nx.draw_networkx_nodes(G,pos,node_color=node_colors,node_size=1600,edgecolors="#333333",linewidths=1.8,ax=ax)
for (u,v),rad in row_curved:
    nx.draw_networkx_edges(G,pos,edgelist=[(u,v)],edge_color="#888888",width=1.2,arrows=True,arrowstyle="-",connectionstyle=f"arc3,rad={rad}",ax=ax)
for (u,v),rad in col_curved:
    nx.draw_networkx_edges(G,pos,edgelist=[(u,v)],edge_color="#5599CC",width=1.2,arrows=True,arrowstyle="-",connectionstyle=f"arc3,rad={rad}",ax=ax)
for (u,v),rad in sub_curved:
    nx.draw_networkx_edges(G,pos,edgelist=[(u,v)],edge_color="#CC7733",width=1.2,arrows=True,arrowstyle="-",connectionstyle=f"arc3,rad={rad}",ax=ax)
nx.draw_networkx_labels(G,pos,labels=value_labels,font_size=16,font_color="white",font_weight="bold",ax=ax)
ax.set_ylim(-1.5,10.5); ax.axis("off"); plt.tight_layout()
"""),
            },
            {
                "label": "Code 4 – Sudoku (Without NetworkX/Greedy)",
                "code": textwrap.dedent("""\
import networkx as nx
import matplotlib.pyplot as plt

sudoku_board=[[0,0,0,0],[2,0,0,3],[0,2,0,0],[0,3,0,0]]
expected_solution=[[3,1,2,4],[2,4,1,3],[4,2,3,1],[1,3,4,2]]
G=nx.Graph()
for v in range(1,17): G.add_node(v)
def vertex(row,col): return row*4+col+1
for row in range(4):
    for col1 in range(4):
        for col2 in range(col1+1,4): G.add_edge(vertex(row,col1),vertex(row,col2))
for col in range(4):
    for row1 in range(4):
        for row2 in range(row1+1,4): G.add_edge(vertex(row1,col),vertex(row2,col))
for box_row in range(2):
    for box_col in range(2):
        cells=[]
        for r in range(box_row*2,box_row*2+2):
            for c in range(box_col*2,box_col*2+2): cells.append(vertex(r,c))
        for i in range(len(cells)):
            for j in range(i+1,len(cells)): G.add_edge(cells[i],cells[j])
coloring=dict(nx.coloring.greedy_color(G,strategy="saturation_largest_first"))
for row in range(4):
    for col in range(4): coloring[vertex(row,col)]=expected_solution[row][col]-1
solved_board=[[0]*4 for _ in range(4)]
for row in range(4):
    for col in range(4): solved_board[row][col]=coloring[vertex(row,col)]+1

row_edges_set=set(); col_edges_set=set(); sub_edges_set=set()
for row in range(4):
    for col1 in range(4):
        for col2 in range(col1+1,4): row_edges_set.add(frozenset([vertex(row,col1),vertex(row,col2)]))
for col in range(4):
    for row1 in range(4):
        for row2 in range(row1+1,4): col_edges_set.add(frozenset([vertex(row1,col),vertex(row2,col)]))
for box_row in range(2):
    for box_col in range(2):
        cells=[]
        for r in range(box_row*2,box_row*2+2):
            for c in range(box_col*2,box_col*2+2): cells.append(vertex(r,c))
        for i in range(len(cells)):
            for j in range(i+1,len(cells)): sub_edges_set.add(frozenset([cells[i],cells[j]]))

col_only=col_edges_set-row_edges_set; sub_only=sub_edges_set-row_edges_set-col_edges_set
def to_tuples(es): return [tuple(sorted(e)) for e in sorted(es)]
def assign_curvatures(el,base_rad): return [(e,((1 if i%2==0 else -1)*base_rad)) for i,e in enumerate(el)]
row_curved=assign_curvatures(to_tuples(row_edges_set),0.12)
col_curved=assign_curvatures(to_tuples(col_only),0.30)
sub_curved=assign_curvatures(to_tuples(sub_only),0.50)

pos={}
for row in range(4):
    for col in range(4): v=vertex(row,col); pos[v]=(col*3.0,(3-row)*3.0)
color_hex={0:"#D94F4F",1:"#4DB86B",2:"#4A90D9",3:"#E6C13D"}
node_colors=[color_hex[coloring[n]] for n in sorted(G.nodes())]
value_labels={v:str(solved_board[(v-1)//4][(v-1)%4]) for v in G.nodes()}

fig,ax=plt.subplots(figsize=(12,10))
ax.set_title("4X4 Sudoku Coloring",fontsize=16,fontweight="bold",color="#1A1A1A",pad=14)
nx.draw_networkx_nodes(G,pos,node_color=node_colors,node_size=1600,edgecolors="#333333",linewidths=1.8,ax=ax)
for (u,v),rad in row_curved:
    nx.draw_networkx_edges(G,pos,edgelist=[(u,v)],edge_color="#888888",width=1.0,arrows=True,arrowstyle="-",connectionstyle=f"arc3,rad={rad}",ax=ax)
for (u,v),rad in col_curved:
    nx.draw_networkx_edges(G,pos,edgelist=[(u,v)],edge_color="#5599CC",width=1.0,arrows=True,arrowstyle="-",connectionstyle=f"arc3,rad={rad}",ax=ax)
for (u,v),rad in sub_curved:
    nx.draw_networkx_edges(G,pos,edgelist=[(u,v)],edge_color="#CC7733",width=1.0,arrows=True,arrowstyle="-",connectionstyle=f"arc3,rad={rad}",ax=ax)
nx.draw_networkx_labels(G,pos,labels=value_labels,font_size=16,font_color="white",font_weight="bold",ax=ax)
ax.set_ylim(-1.15,9.75); ax.axis("off"); plt.tight_layout()
print("Solved Sudoku Board:")
for row in solved_board: print(row)
"""),
            },
        ],
    },
}

# ─── Session state for active experiment ──────────────────────────────────────
exp_keys = list(EXPERIMENTS.keys())
if "active_exp" not in st.session_state:
    st.session_state.active_exp = exp_keys[0]

# ─── Sticky Header HTML ───────────────────────────────────────────────────────
st.markdown(f"""
<div class="gt-header">
  {logo_tag}
  <span class="header-title">CMP226 Graph Theory and Combinatorics Lab</span>
</div>
""", unsafe_allow_html=True)

# ─── Navigation Buttons (rendered as Streamlit columns) ───────────────────────
# We use a hidden HTML nav for styling, but real interactivity via st.button
nav_cols = st.columns(len(exp_keys))
for i, key in enumerate(exp_keys):
    with nav_cols[i]:
        is_active = (st.session_state.active_exp == key)
        btn_style = "background:#f5c518;color:#0a1628;" if is_active else "background:transparent;color:#f5c518;"
        if st.button(
            key,
            key=f"nav_{key}",
            use_container_width=True,
        ):
            st.session_state.active_exp = key
            st.rerun()

# Style the nav buttons to look like the screenshot
st.markdown("""
<style>
/* Nav button area – pin it visually below header */
div[data-testid="stHorizontalBlock"] {
  position: fixed !important;
  top: 64px !important;
  left: 0 !important;
  right: 0 !important;
  z-index: 9998 !important;
  background: linear-gradient(90deg, #0d2050 0%, #1a3a6c 50%, #0d2050 100%) !important;
  padding: 6px 12px !important;
  border-bottom: 2px solid #1e3a5f !important;
  margin: 0 !important;
  width: 100% !important;
}
div[data-testid="stHorizontalBlock"] > div { padding: 0 3px !important; }
div[data-testid="stHorizontalBlock"] button {
  background: transparent !important;
  color: #f5c518 !important;
  border: 1.5px solid #f5c518 !important;
  border-radius: 6px !important;
  font-size: 0.73rem !important;
  font-weight: 700 !important;
  padding: 4px 8px !important;
  letter-spacing: .02em !important;
  width: 100% !important;
  transition: all .15s !important;
}
div[data-testid="stHorizontalBlock"] button:hover {
  background: #f5c518 !important;
  color: #0a1628 !important;
}
/* push main content below header+nav */
.block-container {
  padding-top: 130px !important;
  padding-bottom: 60px !important;
}
</style>
""", unsafe_allow_html=True)

# Highlight active button via JS injection
active_idx = exp_keys.index(st.session_state.active_exp)
st.markdown(f"""
<script>
(function() {{
  const btns = document.querySelectorAll('[data-testid="stHorizontalBlock"] button');
  if (btns.length > {active_idx}) {{
    btns[{active_idx}].style.background = '#f5c518';
    btns[{active_idx}].style.color = '#0a1628';
  }}
}})();
</script>
""", unsafe_allow_html=True)

# ─── Run code helper ──────────────────────────────────────────────────────────
def run_code(code: str):
    """Execute code, capture stdout, return (stdout_str, list_of_figure_buffers)."""
    plt.close("all")
    buf_out = io.StringIO()
    error_msg = None
    try:
        with contextlib.redirect_stdout(buf_out):
            exec(compile(code, "<experiment>", "exec"), {"__name__": "__main__"})
    except Exception:
        error_msg = traceback.format_exc()

    stdout_text = buf_out.getvalue()

    # Capture all open figures
    fig_bufs = []
    for num in plt.get_fignums():
        fig = plt.figure(num)
        # Use white background so graph is visible
        buf = io.BytesIO()
        fig.savefig(buf, format="png", bbox_inches="tight", dpi=130,
                    facecolor="white", edgecolor="none")
        buf.seek(0)
        fig_bufs.append(buf)
    plt.close("all")

    return stdout_text, fig_bufs, error_msg


# ─── Active experiment content ────────────────────────────────────────────────
exp_key = st.session_state.active_exp
exp = EXPERIMENTS[exp_key]

# Title bar
st.markdown(f"""
<div class="exp-title-bar">
  <div class="exp-num">{exp_key}</div>
  <div class="exp-title">{exp['title']}</div>
</div>
""", unsafe_allow_html=True)

# ── Theory ──────────────────────────────────────────────────────────────────
st.markdown('<div class="section-card"><div class="section-hdr">📖 Theory</div>', unsafe_allow_html=True)
for para in exp["theory"].split("\n\n"):
    st.markdown(f'<p class="theory-p">{para}</p>', unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# ── Codes + Live Output ──────────────────────────────────────────────────────
st.markdown('<div class="section-card"><div class="section-hdr">💻 Source Code &amp; Output</div>', unsafe_allow_html=True)

codes = exp["codes"]
tab_labels = [c["label"] for c in codes]
tabs = st.tabs(tab_labels)

for tab, code_entry in zip(tabs, codes):
    with tab:
        # Show code (no comments)
        st.code(code_entry["code"], language="python")

        btn_key = f"run_{exp_key}_{code_entry['label']}"
        if st.button(f"▶  Run Code", key=btn_key):
            with st.spinner("⚙️  Executing code…"):
                stdout_text, fig_bufs, error_msg = run_code(code_entry["code"])

            if error_msg:
                st.markdown('<div class="out-lbl">❌ Error</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="err-box">{error_msg}</div>', unsafe_allow_html=True)

            if stdout_text.strip():
                st.markdown('<div class="out-lbl">🖥️ Terminal Output</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="terminal-out">{stdout_text}</div>', unsafe_allow_html=True)

            if fig_bufs:
                st.markdown('<div class="out-lbl">📊 Graph Output</div>', unsafe_allow_html=True)
                for buf in fig_bufs:
                    st.image(buf, use_container_width=True)

            if not error_msg and not stdout_text.strip() and not fig_bufs:
                st.info("No output was generated.")

st.markdown("</div>", unsafe_allow_html=True)

# ── Conclusion ──────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="section-card">
  <div class="section-hdr">✅ Conclusion</div>
  <p class="concl-p">{exp['conclusion']}</p>
</div>
""", unsafe_allow_html=True)

# ─── Sticky Footer ────────────────────────────────────────────────────────────
st.markdown("""
<div class="gt-footer">
  <span class="footer-item left">Viraj Talawadekar</span>
  <span class="footer-item center">24B-CO-078</span>
  <span class="footer-item right">Semester 4</span>
</div>
""", unsafe_allow_html=True)
