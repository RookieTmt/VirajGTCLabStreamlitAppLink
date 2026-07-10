import copy
import matplotlib.pyplot as plt
import networkx as nx

sudoku = [[0, 0, 0, 3], [0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 3, 0]]

unsolved = copy.deepcopy(sudoku)
SIZE = 4
SUBGRID = 2

print("\nInitial Sudoku:\n")
for row in sudoku:
    print(row)

print("\nSteps:\n")
def is_valid(board, row, col, num):
    for x in range(SIZE):
        if board[row][x] == num:
            return False

    for x in range(SIZE):
        if board[x][col] == num:
            return False

    start_row = row - row % SUBGRID
    start_col = col - col % SUBGRID
    for i in range(SUBGRID):
        for j in range(SUBGRID):
            if board[start_row + i][start_col + j] == num:
                return False

    return True 


def solve(board):
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == 0:
                for num in range(1, SIZE + 1):
                    if is_valid(board, row, col, num):
                        print(f"Pick cell ({row+1},{col+1}) -> Assign {num}")
                        board[row][col] = num

                        if solve(board):
                            return True

                        print(f"Backtrack cell ({row+1},{col+1})")
                        board[row][col] = 0
                return False
    return True


G = nx.Graph()
for row in range(SIZE):
    for col in range(SIZE):
        G.add_node((row, col))

for row in range(SIZE):
    for col in range(SIZE):
        # Row constraints
        for k in range(SIZE):
            if k != col:
                G.add_edge((row, col), (row, k))

        for k in range(SIZE):
            if k != row:
                G.add_edge((row, col), (k, col))

        start_row = row - row % SUBGRID
        start_col = col - col % SUBGRID
        for i in range(start_row, start_row + SUBGRID):
            for j in range(start_col, start_col + SUBGRID):
                if (i, j) != (row, col):
                    G.add_edge((row, col), (i, j))

solve(sudoku)

print("\nSolved Sudoku:\n")
for row in sudoku:
    print(row)
pos = {}
for row in range(SIZE):
    for col in range(SIZE):
        pos[(row, col)] = (col, -row)

unsolved_labels = {}
for row in range(SIZE):
    for col in range(SIZE):
        value = unsolved[row][col]
        if value == 0:
            unsolved_labels[(row, col)] = ""
        else:
            unsolved_labels[(row, col)] = str(value)

solved_labels = {}
for row in range(SIZE):
    for col in range(SIZE):
        solved_labels[(row, col)] = str(sudoku[row][col])

colors = {1: "red", 2: "lightblue", 3: "green", 4: "yellow"}

solved_colors = []
for row in range(SIZE):
    for col in range(SIZE):
        solved_colors.append(colors[sudoku[row][col]])

fig, axes = plt.subplots(1, 2, figsize=(14, 7))

nx.draw(
    G,
    pos,
    ax=axes[0],
    labels=unsolved_labels,
    with_labels=True,
    node_size=800,
    node_color="white",
    edgecolors="black",
)
axes[0].set_title("Unsolved Sudoku")
nx.draw(
    G,
    pos,
    ax=axes[1],
    labels=solved_labels,
    with_labels=True,
    node_size=800,
    node_color=solved_colors,
    font_weight="bold",
    edgecolors="black",
)
axes[1].set_title("Solved Sudoku")

plt.tight_layout()
plt.show()