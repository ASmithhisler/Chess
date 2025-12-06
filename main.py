

def set_up_board(board, size):
    # Sets up the board dimensions.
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
                        if r == 0:
                            board[r][c] = "R"
                        if r == 7:
                            board[r][c] = "r"
                    if c == 1 or c == 6:
                        if r == 0:
                            board[r][c] = "N"
                        if r == 7:
                            board[r][c] = "n"
                    if c == 2 or c == 5:
                        if r == 0:
                            board[r][c] = "B"
                        if r == 7:
                            board[r][c] = "b"
                    if c == 3:
                        if r == 0:
                            board[r][c] = "Q"
                        if r == 7:
                            board[r][c] = "q"
                    if c == 4:
                        if r == 0:
                            board[r][c] = "K"
                        if r == 7:
                            board[r][c] = "k"
            elif r == 1 or r == 6:
                for c in range(size):
                    if r == 1:
                        board[r][c] = "P"
                    if r == 6:
                        board[r][c] = "p"


board = []
size = 8
set_up_board(board, size)

# Displays the board.
for r in range(size, 0, -1):
    print(board[r - 1])

letters = ["a", "b", "c", "d", "e", "f", "g", "h"]

game_is_on = True
while game_is_on:
    # Gets a move from the player, which must be in algebraic notation.
    move = input("White to move. ")

    # Converts a letter into a number for pawns
    count = -1
    for letter in letters:
        count += 1
        if letter == move[0]:
            file = count
            end_rank = int(move[1]) - 1

    # Moves a pawn.
    for r in range(size):
        if board[r][file] == "P":
            board[r][file] = "X"
            board[end_rank][file] = "P"

    # Displays the board.
    for r in range(size, 0, -1):
        print(board[r - 1])