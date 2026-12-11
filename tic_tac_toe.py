import math

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    print()
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()


def check_winner(board):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]
    if EMPTY not in board:
        return "Draw"
    return None


def minimax(board, depth, is_maximizing):
    result = check_winner(board)
    if result == AI:
        return 10 - depth
    elif result == HUMAN:
        return depth - 10
    elif result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(board, depth + 1, False)
                board[i] = EMPTY
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, depth + 1, True)
                board[i] = EMPTY
                best_score = min(best_score, score)
        return best_score


def best_ai_move(board):
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, 0, False)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                move = i
    return move


def play_game():
    board = [EMPTY] * 9
    print("Tic-Tac-Toe (You = X, AI = O)")
    print("Positions are numbered 1 to 9 (left to right, top to bottom).")
    print_board(board)

    while True:
        # Human turn
        while True:
            try:
                pos = int(input("Enter your move (1-9): ")) - 1
                if 0 <= pos <= 8 and board[pos] == EMPTY:
                    board[pos] = HUMAN
                    break
                print("Invalid move! Cell already occupied or out of range.")
            except ValueError:
                print("Please enter a valid number between 1 and 9.")

        print_board(board)
        winner = check_winner(board)
        if winner:
            break

        # AI turn
        print("AI is thinking...")
        ai_pos = best_ai_move(board)
        board[ai_pos] = AI
        print_board(board)

        winner = check_winner(board)
        if winner:
            break

    if winner == "Draw":
        print("It's a Draw!")
    else:
        print(f"Winner: {winner}!")


if __name__ == "__main__":
    play_game()