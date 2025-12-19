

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


def move_piece(start_rank, end_rank, start_file, end_file, piece_to_move, promo):
    global pieces, board
    if piece_to_move == "K":
        if start_rank + 1 == end_rank or start_rank - 1 == end_rank or start_rank == end_rank:
            if start_file + 1 == end_file or start_file - 1 == end_file or start_file == end_file:
                if board[end_rank][end_file] == "X":
                    board[start_rank][start_file] = "X"
                    board[end_rank][end_file] = "K"
                    return True
                else:
                    return False
            else:
                return False
        else:
            return False
    elif piece_to_move == "B":
        if abs(end_rank - start_rank) == abs(end_file - start_file):

            # Checks if there is a piece in the path.
            # up-right = ++, down-left = --, up-left = +-, down_right = -+.
            no_block = True
            for i in range(abs(end_rank - start_rank) + 1):
                if end_rank - start_rank > 0 and end_file - start_file > 0:
                    if board[start_rank + i][start_file + i] != "X":
                        if board[start_rank + i][start_file + i] == "B":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 and end_file - start_file < 0:
                    if board[start_rank - i][start_file - i] != "X":
                        if board[start_rank - i][start_file - i] == "B":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank > 0 > end_file - start_file:
                    if board[start_rank + i][start_file - i] != "X":
                        if board[start_rank + i][start_file - i] == "B":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 < end_file - start_file:
                    if board[start_rank - i][start_file + i] != "X":
                        if board[start_rank - i][start_file + i] == "B":
                            no_block = True
                        else:
                            no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "B"
                return True
            else:
                return False
        else:
            return False
    elif piece_to_move == "R":
        if ((abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0) or
                (abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0)):

            # Checks if there is a piece in the path.
            # up = +=, down = -=, right = =+, left = =-
            no_block = True
            if abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0:
                for i in range(abs(end_rank - start_rank) + 1):
                    if end_rank - start_rank > 0:
                        if board[start_rank + i][start_file] != "X":
                            if board[start_rank + i][start_file] == "R":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank - i][start_file] != "X":
                            if board[start_rank - i][start_file] == "R":
                                no_block = True
                            else:
                                no_block = False
            elif abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0:
                for i in range(abs(end_file - start_file) + 1):
                    if end_file - start_file > 0:
                        if board[start_rank][start_file + i] != "X":
                            if board[start_rank][start_file + i] == "R":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank][start_file - i] != "X":
                            if board[start_rank][start_file - i] == "R":
                                no_block = True
                            else:
                                no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "R"
                return True
            else:
                return False
        else:
            return False
    elif piece_to_move == "Q":
        if abs(end_rank - start_rank) == abs(end_file - start_file):

            # Checks if there is a piece in the path.
            # up-right = ++, down-left = --, up-left = +-, down_right = -+.
            no_block = True
            for i in range(abs(end_rank - start_rank) + 1):
                if end_rank - start_rank > 0 and end_file - start_file > 0:
                    if board[start_rank + i][start_file + i] != "X":
                        if board[start_rank + i][start_file + i] == "Q":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 and end_file - start_file < 0:
                    if board[start_rank - i][start_file - i] != "X":
                        if board[start_rank - i][start_file - i] == "Q":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank > 0 > end_file - start_file:
                    if board[start_rank + i][start_file - i] != "X":
                        if board[start_rank + i][start_file - i] == "Q":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 < end_file - start_file:
                    if board[start_rank - i][start_file + i] != "X":
                        if board[start_rank - i][start_file + i] == "Q":
                            no_block = True
                        else:
                            no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "Q"
                return True
            else:
                return False
        if ((abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0) or
                (abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0)):

            # Checks if there is a piece in the path.
            # up = +=, down = -=, right = =+, left = =-
            no_block = True
            if abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0:
                for i in range(abs(end_rank - start_rank) + 1):
                    if end_rank - start_rank > 0:
                        if board[start_rank + i][start_file] != "X":
                            if board[start_rank + i][start_file] == "Q":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank - i][start_file] != "X":
                            if board[start_rank - i][start_file] == "Q":
                                no_block = True
                            else:
                                no_block = False
            elif abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0:
                for i in range(abs(end_file - start_file) + 1):
                    if end_file - start_file > 0:
                        if board[start_rank][start_file + i] != "X":
                            if board[start_rank][start_file + i] == "Q":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank][start_file - i] != "X":
                            if board[start_rank][start_file - i] == "Q":
                                no_block = True
                            else:
                                no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "Q"
                return True
            else:
                return False
        else:
            return False
    else:
        if start_rank == 1:
            if start_rank + 2 == end_rank or start_rank + 1 == end_rank:
                if start_rank + 2 == end_rank:
                    if board[start_rank + 1][start_file] != "X":
                        return False
                if board[end_rank][start_file] == "X":
                    board[start_rank][start_file] = "X"
                    board[end_rank][start_file] = "P"
                    return True
                else:
                    return False
            else:
                return False
        elif start_rank + 1 == end_rank:
            if board[end_rank][start_file] == "X":
                board[start_rank][start_file] = "X"
                if end_rank == 7:
                    promote(promo, end_rank, start_file)
                else:
                    board[end_rank][start_file] = "P"
                return True
            else:
                return False
        else:
            return False


def capture(start_rank, end_rank, start_file, end_file, piece_to_move, promo):
    global pieces, board
    if piece_to_move == "K":
        if start_rank + 1 == end_rank or start_rank - 1 == end_rank or start_rank == end_rank:
            if start_file + 1 == end_file or start_file - 1 == end_file or start_file == end_file:
                if board[end_rank][end_file] != "X":
                    for piece in pieces:
                        if board[end_rank][end_file] == piece:
                            return False
                    board[start_rank][start_file] = "X"
                    board[end_rank][end_file] = "K"
                    return True
                else:
                    return False
            else:
                return False
        else:
            return False
    elif piece_to_move == "B":
        if abs(end_rank - start_rank) == abs(end_file - start_file):

            # Checks if there is a piece in the path.
            # ++ = up-right, -- = down-left, +- = up-left, -+ = down_right.
            no_block = True
            for i in range(abs(end_rank - start_rank) + 1):
                if end_rank - start_rank > 0 and end_file - start_file > 0:
                    if board[start_rank + i][start_file + i] != "X":
                        if board[start_rank + i][start_file + i] == "B":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 and end_file - start_file < 0:
                    if board[start_rank - i][start_file - i] != "X":
                        if board[start_rank - i][start_file - i] == "B":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank > 0 > end_file - start_file:
                    if board[start_rank + i][start_file - i] != "X":
                        if board[start_rank + i][start_file - i] == "B":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 < end_file - start_file:
                    if board[start_rank - i][start_file + i] != "X":
                        if board[start_rank - i][start_file + i] == "B":
                            no_block = True
                        else:
                            no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "B"
                return True
            else:
                return False
        else:
            return False
    elif piece_to_move == "R":
        if ((abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0) or
                (abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0)):

            # Checks if there is a piece in the path.
            no_block = True
            if abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0:
                for i in range(abs(end_rank - start_rank) + 1):
                    if end_rank - start_rank > 0:
                        if board[start_rank + i][start_file] != "X":
                            if board[start_rank + i][start_file] == "R":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank - i][start_file] != "X":
                            if board[start_rank - i][start_file] == "R":
                                no_block = True
                            else:
                                no_block = False
            elif abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0:
                for i in range(abs(end_file - start_file) + 1):
                    if end_file - start_file > 0:
                        if board[start_rank][start_file + i] != "X":
                            if board[start_rank][start_file + i] == "R":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank][start_file - i] != "X":
                            if board[start_rank][start_file - i] == "R":
                                no_block = True
                            else:
                                no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "R"
                return True
            else:
                return False
        else:
            return False
    elif piece_to_move == "Q":
        if abs(end_rank - start_rank) == abs(end_file - start_file):

            # Checks if there is a piece in the path.
            # up-right = ++, down-left = --, up-left = +-, down_right = -+.
            no_block = True
            for i in range(abs(end_rank - start_rank) + 1):
                if end_rank - start_rank > 0 and end_file - start_file > 0:
                    if board[start_rank + i][start_file + i] != "X":
                        if board[start_rank + i][start_file + i] == "Q":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 and end_file - start_file < 0:
                    if board[start_rank - i][start_file - i] != "X":
                        if board[start_rank - i][start_file - i] == "Q":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank > 0 > end_file - start_file:
                    if board[start_rank + i][start_file - i] != "X":
                        if board[start_rank + i][start_file - i] == "Q":
                            no_block = True
                        else:
                            no_block = False
                elif end_rank - start_rank < 0 < end_file - start_file:
                    if board[start_rank - i][start_file + i] != "X":
                        if board[start_rank - i][start_file + i] == "Q":
                            no_block = True
                        else:
                            no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "R"
                return True
            else:
                return False
        if ((abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0) or
                (abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0)):

            # Checks if there is a piece in the path.
            # up = +=, down = -=, right = =+, left = =-
            no_block = True
            if abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0:
                for i in range(abs(end_rank - start_rank) + 1):
                    if end_rank - start_rank > 0:
                        if board[start_rank + i][start_file] != "X":
                            if board[start_rank + i][start_file] == "Q":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank - i][start_file] != "X":
                            if board[start_rank - i][start_file] == "Q":
                                no_block = True
                            else:
                                no_block = False
            elif abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0:
                for i in range(abs(end_file - start_file) + 1):
                    if end_file - start_file > 0:
                        if board[start_rank][start_file + i] != "X":
                            if board[start_rank][start_file + i] == "Q":
                                no_block = True
                            else:
                                no_block = False
                    else:
                        if board[start_rank][start_file - i] != "X":
                            if board[start_rank][start_file - i] == "Q":
                                no_block = True
                            else:
                                no_block = False
            if not no_block:
                return False

            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = "Q"
                return True
            else:
                return False
        else:
            return False
    else:
        if start_rank + 1 == end_rank:
            for c in range(size):
                if c + 1 == end_file or c - 1 == end_file:
                    if board[end_rank][end_file] != "X":
                        for piece in pieces:
                            if board[end_rank][end_file] == piece:
                                return False
                        board[start_rank][start_file] = "X"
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
        promote_to = input("What do you want to promote to? (Q, R, B, or N): ").upper()
    else:
        promote_to = piece

    if promote_to == "Q" or promote_to == "R" or promote_to == "B" or promote_to == "N":
        board[end_rank][end_file] = promote_to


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
    can_breakout = False

    promo = None

    # Gets a move from the player, which must be in algebraic notation.
    move = input("White to move: ")
    print()

    # Checks for the piece being moved.
    try:
        for piece in pieces:
            if move[0] == piece:
                piece_to_move = piece
                break
            elif piece == "P":
                piece_to_move = piece
    except IndexError:
        valid = False

    if valid:
        # Checks for a promotion (if specified in the move).
        if piece_to_move == "P":
            if len(move) > 2:
                if move[1] == "x" and len(move) > 4:
                    try:
                        promo = move[5].upper()
                    except IndexError:
                        promo = move[4].upper()
                elif move[1] != "x":
                    try:
                        promo = move[2].upper()
                    except IndexError:
                        promo = move[3].upper()
                i = -1
                for piece in pieces:
                    i += 1
                    if 1 <= i <= 4:
                        if promo == piece:
                            promotion = True

        # Checks the length of non-promotion moves.
        if not promotion:
            if piece_to_move == "P":
                if len(move) < 2:
                    valid = False
            else:
                if len(move) < 3:
                    valid = False

    if valid:
        # Checks for a capture.
        if move[1] == "x":
            if len(move) == 4 or promotion:
                captured = True
        else:
            # Checks the length of non-capturing and non-promotion moves.
            if piece_to_move != "P":
                if len(move) > 3:
                    valid = False
            elif not promotion:
                if len(move) > 2:
                    valid = False

        # Checks if the end position has a valid number in it.
        try:
            if captured:
                int(move[3])
                if int(move[3]) > 8:
                    valid = False
            else:
                if piece_to_move == "P":
                    int(move[1])
                    if int(move[1]) > 8:
                        valid = False
                else:
                    int(move[2])
                    if int(move[2]) > 8:
                        valid = False
        except ValueError:
            valid = False

        # Checks if the end position has a valid letter in it.
        if captured:
            if move[2] not in letters:
                valid = False
        else:
            if piece_to_move == "P":
                if move[0] not in letters:
                    valid = False
            else:
                if move[1] not in letters:
                    valid = False

    # Finds the end pos of a piece w/ or w/o a start pos.
    if valid:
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

        # Moves pieces.
        for r in range(size):
            if can_breakout:
                break
            elif piece_to_move == "P":
                if board[r][start_file] == "P":
                    if captured:
                        valid = capture(r, end_rank, start_file, end_file, piece_to_move, promo)
                    else:
                        valid = move_piece(r, end_rank, start_file, start_file, piece_to_move, promo)

                    if valid:
                        break
                    elif r == 7:
                        valid = False

            for f in range(size):
                if board[r][f] == "K" and piece_to_move == "K":
                    if captured:
                        valid = capture(r, end_rank, f, end_file, piece_to_move, promo)
                    else:
                        valid = move_piece(r, end_rank, f, end_file, piece_to_move, promo)
                    if valid:
                        can_breakout = True
                        break
                elif board[r][f] == "B" and piece_to_move == "B":
                    if captured:
                        valid = capture(r, end_rank, f, end_file, piece_to_move, promo)
                    else:
                        valid = move_piece(r, end_rank, f, end_file, piece_to_move, promo)
                    if valid:
                        can_breakout = True
                        break
                elif board[r][f] == "R" and piece_to_move == "R":
                    if captured:
                        valid = capture(r, end_rank, f, end_file, piece_to_move, promo)
                    else:
                        valid = move_piece(r, end_rank, f, end_file, piece_to_move, promo)
                    if valid:
                        can_breakout = True
                        break
                elif board[r][f] == "Q" and piece_to_move == "Q":
                    if captured:
                        valid = capture(r, end_rank, f, end_file, piece_to_move, promo)
                    else:
                        valid = move_piece(r, end_rank, f, end_file, piece_to_move, promo)
                    if valid:
                        can_breakout = True
                        break

                if r == 7:
                    valid = False

    # Checks for illegal moves.
    if not valid:
        can_show_board = invalid()

    # Displays the board.
    if can_show_board:
        show_board(board, size)
