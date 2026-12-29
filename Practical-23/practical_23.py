"""Practical 23: Tic-Tac-Toe game-playing agent using Minimax."""

HUMAN, AI, EMPTY = "X", "O", " "
WIN_LINES = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7),
             (2,5,8), (0,4,8), (2,4,6)]

def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]
    return None

def minimax(board, maximizing):
    result = winner(board)
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if EMPTY not in board:
        return 0

    if maximizing:
        best = -float("inf")
        for i, cell in enumerate(board):
            if cell == EMPTY:
                board[i] = AI
                best = max(best, minimax(board, False))
                board[i] = EMPTY
        return best
    best = float("inf")
    for i, cell in enumerate(board):
        if cell == EMPTY:
            board[i] = HUMAN
            best = min(best, minimax(board, True))
            board[i] = EMPTY
    return best

def best_move(board):
    best_score, move = -float("inf"), None
    for i, cell in enumerate(board):
        if cell == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score:
                best_score, move = score, i
    return move

def display(board):
    for row in range(3):
        print(" | ".join(board[row*3:row*3+3]))
        if row < 2:
            print("--+---+--")

if __name__ == "__main__":
    board = [EMPTY] * 9
    print("Board positions are numbered 1 to 9:")
    print("1 | 2 | 3\n--+---+--\n4 | 5 | 6\n--+---+--\n7 | 8 | 9")
    while True:
        try:
            move = int(input("Your move (1-9): ")) - 1
            if move not in range(9) or board[move] != EMPTY:
                print("Invalid or occupied position.")
                continue
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue
        board[move] = HUMAN
        if winner(board) or EMPTY not in board:
            break
        ai_move = best_move(board)
        board[ai_move] = AI
        print("\nAI played:")
        display(board)
        if winner(board) or EMPTY not in board:
            break
    print("\nFinal board:")
    display(board)
    print("Result:", winner(board) or "Draw")
