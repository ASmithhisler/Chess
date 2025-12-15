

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


def move_piece(rank, end_rank, start_file, promo):
    global board
    if rank == 1:
        if rank + 2 == end_rank or rank + 1 == end_rank:
            if board[end_rank][start_file] == "X":
                board[rank][start_file] = "X"
                board[end_rank][start_file] = "P"
                return True
            else:
                return False
        else:
            return False
    elif rank + 1 == end_rank:
        if board[end_rank][start_file] == "X":
            board[rank][start_file] = "X"
            if end_rank == 7:
                promote(promo, end_rank, start_file)
            else:
                board[end_rank][start_file] = "P"
            return True
        else:
            return False
    else:
        return False


def capture(rank, end_rank, start_file, end_file, promo):
    global pieces, board
    if rank + 1 == end_rank:
        for c in range(size):
            if c + 1 == end_file or c - 1 == end_file:
                if board[end_rank][end_file] != "X":
                    for piece in pieces:
                        if board[end_rank][end_file] == piece:
                            return False
                    board[rank][start_file] = "X"
                    if end_rank == 7:
                        promote(promo, end_rank, end_file)
                    else:
                        board[end_rank][end_file] = "P"
                    return True

        return False
    else:
        return False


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
pieces = ["K", "Q", "R", "B", "N", "P"]

game_is_on = True
while game_is_on:
    value_err = False
    can_show_board = True
    captured = False
    valid = True
    promotion = False

    promo = None

    # Gets a move from the player, which must be in algebraic notation.
    move = input("White to move: ")
    print()

    for piece in pieces:
        if move[0] == piece:
            piece_to_move = piece
            break
        elif piece == "P":
            piece_to_move = piece

    try:
        if piece_to_move == "P":
            int(move[1])
        else:
            int(move[2])
    except ValueError:
        value_err = True

    if piece_to_move == "P":
        if len(move) > 2:
            if move[1] == "x" and len(move) > 4:
                if move[4] == "=":
                    promo = move[5].upper()
                else:
                    promo = move[4].upper()
            elif move[1] != "x":
                if move[2] == "=":
                    promo = move[3].upper()
                else:
                    promo = move[2].upper()

            i = -1
            for piece in pieces:
                i += 1
                if 1 <= i <= 4:
                    if promo == piece:
                        promotion = True

    if move[1] == "x":
        if len(move) == 4 or promotion:
            captured = True
    elif piece_to_move != "P":
        if len(move) > 3:
            valid = False
    elif not promotion:
        if len(move) > 2:
            valid = False

    if not captured:
        if value_err:
            valid = False

        if piece_to_move == "P":
            if move[0] not in letters:
                valid = False
        else:
            if move[1] not in letters:
                valid = False

    # Pawns ONLY!!!
    count = -1
    for letter in letters:
        count += 1
        if piece_to_move == "P":
            if letter == move[0]:
                start_file = count
                if not captured:
                    end_rank = int(move[1]) - 1
        else:
            if letter == move[1]:
                end_file = count
                end_rank = int(move[2]) - 1

        if captured:
            if letter == move[2]:
                end_file = count
                end_rank = int(move[3]) - 1

    # Pawns
    if valid:
        for r in range(size):
            if piece_to_move == "P":
                if board[r][start_file] == "P":
                    if captured:
                        valid = capture(r, end_rank, start_file, end_file, promo)
                        if valid:
                            break
                else:
                    valid = move_piece(r, end_rank, start_file, promo)
                    if valid:
                        break
            elif r == 7:
                can_show_board = invalid()

    # Checks for illegal moves.
    if not valid:
        can_show_board = invalid()

    # Displays the board.
    if can_show_board:
        show_board(board, size)
