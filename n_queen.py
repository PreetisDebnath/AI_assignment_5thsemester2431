# How this works:
# We place one queen per row starting from row 0.
# For each row, we check every column to see if placing a queen there is safe
# (no other queen in the same column or diagonals above it).
# If it's safe, we place it and move to the next row. If we get stuck, we backtrack.

def safe(board, row, col):
    for r in range(row):
        # check same column or diagonal clash
        if board[r] == col or abs(board[r] - col) == abs(r - row):
            return False
    return True


def n_queen(board, row, n):
    global count
    if row == n:
        count += 1
        positions = [(r + 1, board[r] + 1) for r in range(n)]
        print(f"Solution {count}: {positions}")
        return

    for col in range(n):
        if safe(board, row, col):
            board[row] = col
            n_queen(board, row + 1, n)
            board[row] = -1  # undo move (backtrack)


n = int(input("Enter number of queens: "))
board = [-1] * n
count = 0
print()
print("Queen positions:(r,c) where r=row position and c=column position")
print()
n_queen(board, 0, n)
print()
print("Total solutions:", count)
print()