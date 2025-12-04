size = 8
board = []

# Sets up the size of the board.
for r in range(size):
    row = []
    for c in range(size):
        row.append("X")
    board.append(row)

# Sets up the pieces for the start of the game.
for r in range(size):
    if 0 <= r <= 1 or 6 <= r <= 7:
        if r == 0 or r == 7:
            for c in range(size):
                if c == 0 or c == 7:
                    board[r][c] = "R"
                if c == 1 or c == 6:
                    board[r][c] = "K"
                if c == 2 or c == 5:
                    board[r][c] = "B"
                if c == 3:
                    board[r][c] = "Q"
                if c == 4:
                    board[r][c] = "K"
        elif r == 1 or r == 6:
            for c in range(size):
                board[r][c] = "P"

# Displays the board.
for r in range(size):
    print(board[r])
