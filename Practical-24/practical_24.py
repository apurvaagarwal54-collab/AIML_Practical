"""Practical 24: Alpha-Beta pruning for a game tree."""

def minimax_alpha_beta(node, depth, alpha, beta, maximizing, tree, visited):
    visited.append(node)
    if depth == 0 or node not in tree:
        return tree.get(node, node)

    if maximizing:
        value = -float("inf")
        for child in tree[node]:
            value = max(value, minimax_alpha_beta(
                child, depth - 1, alpha, beta, False, tree, visited))
            alpha = max(alpha, value)
            if alpha >= beta:
                break  # Prune remaining children.
        return value

    value = float("inf")
    for child in tree[node]:
        value = min(value, minimax_alpha_beta(
            child, depth - 1, alpha, beta, True, tree, visited))
        beta = min(beta, value)
        if beta <= alpha:
            break
    return value

if __name__ == "__main__":
    # Leaves have utility values; internal nodes list their children.
    game_tree = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F", "G"],
        "D": [3, 5],
        "E": [6, 9],
        "F": [1, 2],
        "G": [0, -1],
    }
    visited = []
    result = minimax_alpha_beta("A", 3, -float("inf"), float("inf"),
                                True, game_tree, visited)
    print("Optimal minimax value:", result)
    print("Visited nodes:", visited)
    print("Visited leaf count:", sum(isinstance(n, int) for n in visited))
