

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


def show_board(board, size):
    for r in range(size, 0, -1):
        print(f"[{r}] {board[r - 1]}")
    print("[+]  [a]  [b]  [c]  [d]  [e]  [f]  [g]  [h] ")


def invalid():
    print("Invalid move!")
    return False


board = []
size = 8
set_up_board(board, size)

# Displays the board.
show_board(board, size)

letters = ["a", "b", "c", "d", "e", "f", "g", "h"]

can_show_board = True
game_is_on = True
while game_is_on:
    # Gets a move from the player, which must be in algebraic notation.
    can_show_board = True
    move = input("White to move: ").lower()
    print()

    if move[0] not in letters:
        can_show_board = invalid()
        move = "Invalid"

    try:
        int(move[1])
    except ValueError:
        can_show_board = invalid()
        move = "Invalid"

    # Converts a letter into a number for pawns
    count = -1
    for letter in letters:
        count += 1
        if letter == move[0]:
            file = count
            end_rank = int(move[1]) - 1

    # Moves a pawn.
    if move != "Invalid":
        for r in range(size):
            if board[r][file] == "P":
                if r == 1:
                    if r + 2 == end_rank or r + 1 == end_rank:
                        if board[end_rank][file] == "X":
                            board[r][file] = "X"
                            board[end_rank][file] = "P"
                        else:
                            can_show_board = invalid()
                    else:
                        can_show_board = invalid()
                elif r + 1 == end_rank:
                    if board[end_rank][file] == "X":
                        board[r][file] = "X"
                        if end_rank == 7:
                            try:
                                promo = move[3].upper()
                            except IndexError:
                                promo = input("What do you want to promote to? (Q, R, B, or N): ").upper()
                            finally:
                                if promo == "Q" or promo == "R" or promo == "B" or promo == "N":
                                    board[end_rank][file] = promo
                        else:
                            board[end_rank][file] = "P"
                    else:
                        can_show_board = invalid()
                else:
                    can_show_board = invalid()
                break

    # Displays the board.
    if can_show_board:
        show_board(board, size, letters)
