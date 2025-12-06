size = 8
board = []
letters = ["a", "b", "c", "d", "e", "f", "g", "h"]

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
                    board[r][c] = "N"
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

game_is_on = True
while game_is_on:
    # Gets a move from the player, which must be in algebraic notation.
    move = input("What is your move? ")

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
    for r in range(size):
        print(board[r])