from curses import start_color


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
                        # if r == 7:
                        #     board[r][c] = "r"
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
                    # if r == 6:
                    #     board[r][c] = "p"


def show_board(board, size):
    for r in range(size, 0, -1):
        print(f"[{r}] {board[r - 1]}")
    print("[+]  [a]  [b]  [c]  [d]  [e]  [f]  [g]  [h] ")


def promote(piece, end_rank, end_file):
    if piece is None:
        promo = input("What do you want to promote to? (Q, R, B, or N): ").upper()
    else:
        promo = piece

    if promo == "Q" or promo == "R" or promo == "B" or promo == "N":
        board[end_rank][end_file] = promo


def invalid():
    print("Invalid move!")
    return False


board = []
size = 8
set_up_board(board, size)

# Displays the board.
show_board(board, size)

letters = ["a", "b", "c", "d", "e", "f", "g", "h"]

game_is_on = True
while game_is_on:
    value_error = False
    can_show_board = True
    capture = False
    valid_capt = False
    promotion = False

    # Gets a move from the player, which must be in algebraic notation.
    move = input("White to move: ").lower()
    print()

    try:
        int(move[1])
    except ValueError:
        value_error = True

    if len(move) > 2:
        if move[1] == "x":
            if move[4] == "=":
                promo = move[5].upper()
            else:
                promo = move[4].upper()
        else:
            if move[2] == "=":
                promo = move[3].upper()
            else:
                promo = move[2].upper()

        if promo == "Q" or promo == "R" or promo == "B" or promo == "N":
            promotion = True

    if move[1] == "x":
        if len(move) == 4 or promotion:
            capture = True
    elif not promotion:
        if len(move) > 2 or move[0] not in letters or value_error:
            can_show_board = invalid()
            move = "Invalid"

    # Converts a letter into a number for pawns
    count = -1
    for letter in letters:
        count += 1
        if letter == move[0]:
            start_file = count
            if not capture:
                end_rank = int(move[1]) - 1
        if capture:
            if letter == move[2]:
                end_file = count
                end_rank = int(move[3]) - 1

    # Moves a pawn.
    if move != "Invalid":
        for r in range(size):
            if board[r][start_file] == "P":
                if capture:
                    if r + 1 == end_rank:
                        for c in range(size):
                            if c + 1 == end_file or c - 1 == end_file:
                                if board[end_rank][end_file] != "X":
                                    board[r][start_file] = "X"
                                    if end_rank == 7:
                                        promote(promo, end_rank, end_file)
                                    else:
                                        board[end_rank][end_file] = "P"
                                    valid_capt = True
                                else:
                                    can_show_board = invalid()
                                break
                            elif c == 7:
                                can_show_board = invalid()
                                break
                elif r == 1:
                    if r + 2 == end_rank or r + 1 == end_rank:
                        if board[end_rank][start_file] == "X":
                            board[r][start_file] = "X"
                            board[end_rank][start_file] = "P"
                    else:
                        can_show_board = invalid()
                    break
                elif r + 1 == end_rank:
                    if board[end_rank][start_file] == "X":
                        board[r][start_file] = "X"
                        if end_rank == 7:
                            promote(promo, end_rank, start_file)
                        else:
                            board[end_rank][start_file] = "P"
                    else:
                        can_show_board = invalid()
                    break
            elif valid_capt:
                break
            elif r == 7:
                can_show_board = invalid()

    # Displays the board.
    if can_show_board:
        show_board(board, size)
