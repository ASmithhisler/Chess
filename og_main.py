import operator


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


def show_board(board, size, player, flip_board):
    if flip_board:
        if player == "black":
            for r in range(size):
                print(f"[{r + 1}] {board[r]}")
            print("[+]  [a]  [b]  [c]  [d]  [e]  [f]  [g]  [h] ")
    else:
        for r in range(size, 0, -1):
            print(f"[{r}] {board[r - 1]}")
        print("[+]  [a]  [b]  [c]  [d]  [e]  [f]  [g]  [h] ")


def move_pawn(start_rank, end_rank, start_file, end_file, piece_to_move, captured, promo, pieces, player):
    global board, size

    operators = {
        "+": operator.add,
        "-": operator.sub,
    }

    if player == "white":
        sign = "+"
    else:
        sign = "-"

    if (start_rank == 1 and not captured and player == "white") or (
            start_rank == 6 and not captured and player == "black"):
        if operators[sign](start_rank, 2) == end_rank or operators[sign](start_rank, 1) == end_rank:
            if operators[sign](start_rank, 2) == end_rank:
                if board[operators[sign](start_rank, 1)][start_file] != "X":
                    return False
            if board[end_rank][start_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][start_file] = piece_to_move
                return True
            else:
                return False
        else:
            return False
    elif operators[sign](start_rank, 1) == end_rank:
        if captured:
            if start_file + 1 == end_file or start_file - 1 == end_file:
                if board[end_rank][end_file] != "X":
                    for piece in pieces:
                        if board[end_rank][end_file] == piece:
                            return False
                    board[start_rank][start_file] = "X"
                    if end_rank == 7 or end_rank == 0:
                        promote(promo, end_rank, end_file)
                    else:
                        board[end_rank][end_file] = piece_to_move
                    return True
                else:
                    return False
            else:
                return False
        else:
            if board[end_rank][start_file] == "X":
                board[start_rank][start_file] = "X"
                if end_rank == 7 or end_rank == 0:
                    promote(promo, end_rank, start_file)
                else:
                    board[end_rank][start_file] = piece_to_move
                return True
            else:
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


def move_king(start_rank, end_rank, start_file, end_file, piece_to_move, captured, castled_ks, castled_qs, pieces):
    global board, size
    if castled_ks or castled_qs:
        return castle(castled_ks, castled_qs, start_rank, start_file, piece_to_move, pieces)
    elif start_rank + 1 == end_rank or start_rank - 1 == end_rank or start_rank == end_rank:
        if start_file + 1 == end_file or start_file - 1 == end_file or start_file == end_file:
            if captured:
                if board[end_rank][end_file] != "X":
                    for piece in pieces:
                        if board[end_rank][end_file] == piece:
                            return False
                    board[start_rank][start_file] = "X"
                    board[end_rank][end_file] = piece_to_move
                    return True
                else:
                    return False
            else:
                if board[end_rank][end_file] == "X":
                    board[start_rank][start_file] = "X"
                    board[end_rank][end_file] = piece_to_move
                    return True
                else:
                    return False
        else:
            return False
    else:
        return False


def castle(castled_ks, castled_qs, start_rank, start_file, piece_to_move, pieces):
    if castled_ks:
        for i in range(abs(start_file - start_file + 3) - 2):
            if board[start_rank][start_file + i] != "X":
                if board[start_rank][start_file + i] != piece_to_move:
                    return False

        board[start_rank][start_file] = "X"
        board[start_rank][start_file + 2] = piece_to_move

        board[start_rank][start_file + 3] = "X"
        board[start_rank][start_file + 1] = pieces[2]
        return True
    elif castled_qs:
        for i in range(abs(start_file - start_file + 4) - 2):
            if board[start_rank][start_file - i] != "X":
                if board[start_rank][start_file - i] != piece_to_move:
                    return False

        board[start_rank][start_file] = "X"
        board[start_rank][start_file - 2] = piece_to_move

        board[start_rank][start_file - 4] = "X"
        board[start_rank][start_file - 1] = pieces[2]
        return True
    else:
        return False


def checks(pieces, opp_pieces, player, rank, file, square):
    global board, size

    blocked_up_right = False; blocked_down_left = False; blocked_up_left = False; blocked_down_right = False
    for i in range(1, size):
        if rank + i < 8 and file + i < 8 and not blocked_up_right:
            if board[rank + i][file + i] != "X":
                if (board[rank + 1][file + 1] == opp_pieces[0] or board[rank + i][file + i] == opp_pieces[1] or
                        board[rank + i][file + i] == opp_pieces[3]):
                    return True, "up_right"
                else:
                    blocked_up_right = True

                if player == "white" and square == "closed":
                    if board[rank + 1][file + 1] == opp_pieces[5]:
                        return True, "up_right"
        if rank - i >= 0 and file - i >= 0 and not blocked_down_left:
            if board[rank - i][file - i] != "X":
                if (board[rank - 1][file - 1] == opp_pieces[0] or board[rank - i][file - i] == opp_pieces[1] or
                        board[rank - i][file - i] == opp_pieces[3]):
                    return True, "down_left"
                else:
                    blocked_down_left = True

                if player == "black" and square == "closed":
                    if board[rank - 1][file - 1] == opp_pieces[5]:
                        return True, "down_left"
        if rank + i < 8 and file - i >= 0 and not blocked_up_left:
            if board[rank + i][file - i] != "X":
                if (board[rank + 1][file - 1] == opp_pieces[0] or board[rank + i][file - i] == opp_pieces[1] or
                        board[rank + i][file - i] == opp_pieces[3]):
                    return True, "up_left"
                else:
                    blocked_up_left = True

                if player == "white" and square == "closed":
                    if board[rank + 1][file - 1] == opp_pieces[5]:
                        return True, "up_left"
        if rank - i >= 0 and file + i < 8 and not blocked_down_right:
            if board[rank - i][file + i] != "X":
                if (board[rank - 1][file + 1] == opp_pieces[0] or board[rank - i][file + i] == opp_pieces[1] or
                        board[rank - i][file + i] == opp_pieces[3]):
                    return True, "down_right"
                else:
                    blocked_down_right = True

                if player == "black" and square == "closed":
                    if board[rank - 1][file + 1] == opp_pieces[5]:
                        return True, "down_right"

    blocked_up = False; blocked_down = False; blocked_right = False; blocked_left = False
    for i in range(1, size):
        if rank + i < 8 and not blocked_up:
            if board[rank + i][file] != "X":
                if (board[rank + 1][file] == opp_pieces[0] or board[rank + i][file] == opp_pieces[1] or
                        board[rank + i][file] == opp_pieces[2]):
                    return True, "up"
                else:
                    blocked_up = True

                if player == "white" and square == "open":
                    if rank + i == 6:
                        if board[rank + 1][file] == opp_pieces[5] or board[rank + 2][file] == opp_pieces[5]:
                            return True, "up"
                    if board[rank + 1][file] == opp_pieces[5]:
                        return True, "up"
        if rank - i >= 0 and not blocked_down:
            if board[rank - i][file] != "X":
                if (board[rank - 1][file] == opp_pieces[0] or board[rank - i][file] == opp_pieces[1] or
                        board[rank - i][file] == opp_pieces[2]):
                    return True, "down"
                else:
                    blocked_down = True

                if player == "black" and square == "open":
                    if rank - i == 1:
                        if board[rank - 1][file] == opp_pieces[5] or board[rank - 2][file] == opp_pieces[5]:
                            return True, "down"
                    if board[rank - 1][file] == opp_pieces[5]:
                        return True, "down"
        if file + i < 8 and not blocked_right:
            if board[rank][file + i] != "X":
                if (board[rank][file + i] == opp_pieces[0] or board[rank][file + i] == opp_pieces[1] or
                        board[rank][file + i] == opp_pieces[2]):
                    return True, "right"
                else:
                    blocked_right = True
        if file - i >= 0 and not blocked_left:
            if board[rank][file - i] != "X":
                if (board[rank][file - i] == opp_pieces[0] or board[rank][file - i] == opp_pieces[1] or
                        board[rank][file - i] == opp_pieces[2]):
                    return True, "left"
                else:
                    blocked_left = True

    if rank + 2 < 8:
        if file + 1 < 8:
            if board[rank + 2][file + 1] == opp_pieces[4]:
                return True, "knight"
        if file - 1 >= 0:
            if board[rank + 2][file - 1] == opp_pieces[4]:
                return True, "knight"

    if rank - 2 >= 0:
        if file + 1 < 8:
            if board[rank - 2][file + 1] == opp_pieces[4]:
                return True, "knight"
        if file - 1 >= 0:
            if board[rank - 2][file - 1] == opp_pieces[4]:
                return True, "knight"

    if file + 2 < 8:
        if rank + 1 < 8:
            if board[rank + 1][file + 2] == opp_pieces[4]:
                return True, "knight"
        if rank - 1 >= 0:
            if board[rank - 1][file + 2] == opp_pieces[4]:
                return True, "knight"

    if file - 2 >= 0:
        if rank + 1 < 8:
            if board[rank + 1][file - 2] == opp_pieces[4]:
                return True, "knight"
        if rank - 1 >= 0:
            if board[rank - 1][file - 2] == opp_pieces[4]:
                return True, "knight"

    return False, "null"


def checkmate(pieces, opp_pieces, player, opp_player, check_dir):
    global board, size
    r = 0
    for row in board:
        f = 0
        for tile in row:
            if tile == pieces[0]:
                rank = r
                file = f
                break
            f += 1
        r += 1

    can_block = block_check(opp_pieces, pieces, opp_player, player, rank, file, check_dir)
    if not can_block:
        if rank + 1 < 8:
            occupied_up = move_out_of_check(pieces, opp_pieces, player, rank, 1, file, 0, "up")
        else:
            occupied_up = True

        if rank + 1 < 8 and file + 1 < 8:
            occupied_up_right = move_out_of_check(pieces, opp_pieces, player, rank, 1, file, 1, "up_right")
        else:
            occupied_up_right = True

        if file + 1 < 8:
            occupied_right = move_out_of_check(pieces, opp_pieces, player, rank, 0, file, 1, "right")
        else:
            occupied_right = True

        if rank - 1 >= 0 and file + 1 < 8:
            occupied_down_right = move_out_of_check(pieces, opp_pieces, player, rank, -1, file, 1, "down_right")
        else:
            occupied_down_right = True

        if rank - 1 >= 0:
            occupied_down = move_out_of_check(pieces, opp_pieces, player, rank, -1, file, 0, "down")
        else:
            occupied_down = True

        if rank - 1 >= 0 and file - 1 >= 0:
            occupied_down_left = move_out_of_check(pieces, opp_pieces, player, rank, -1, file, -1, "down_left")
        else:
            occupied_down_left = True

        if file - 1 >= 0:
            occupied_left = move_out_of_check(pieces, opp_pieces, player, rank, 1, file, -1, "left")
        else:
            occupied_left = True

        if rank + 1 < 8 and file - 1 >= 0:
            occupied_up_left = move_out_of_check(pieces, opp_pieces, player, rank, 1, file, -1, "up_left")
        else:
            occupied_up_left = True

        if (occupied_up and occupied_down and occupied_right and occupied_left and
                occupied_up_left and occupied_up_right and occupied_down_left and occupied_down_right):
            return True
        return True
    else:
        return False


def move_out_of_check(pieces, opp_pieces, player, rank, rank_mod, file, file_mod, direction):
    if rank + 1 < 8 and file + 1 < 8:
        if board[rank + rank_mod][file + file_mod] == "X":
            return checks(pieces, opp_pieces, player, (rank + rank_mod), (file + file_mod), "closed")[0]
        else:
            return True
    else:
        return True


def block_check(pieces, opp_pieces, player, opp_player, rank, file, check_dir):
    global board, size

    if check_dir == "up_right" or check_dir == "down_right" or check_dir == "down_left" or check_dir == "up_left":
        for i in range(1, size):
            if rank + i < 8 and file + i < 8 and check_dir == "up_right":
                if board[rank + i][file + i] == "X":
                    if checks(pieces, opp_pieces, player, (rank + i), (file + i), "open")[0]:
                        return True
                if board[rank + i][file + i] != "X":
                    if checks(opp_pieces, pieces, opp_player, (rank + i), (file + i), "closed")[0]:
                        return True
            if rank - i >= 0 and file - i >= 0 and check_dir == "down_left":
                if board[rank - i][file - i] == "X":
                    if checks(pieces, opp_pieces, player, (rank - i), (file - i), "open")[0]:
                        return True
                if board[rank - i][file - i] != "X":
                    if checks(opp_pieces, pieces, opp_player, (rank - i), (file - i), "closed")[0]:
                        return True
            if rank + i < 8 and file - i >= 0 and check_dir == "up_left":
                if board[rank + i][file - i] == "X":
                    if checks(pieces, opp_pieces, player, (rank + i), (file - i), "open")[0]:
                        return True
                if board[rank + i][file - i] != "X":
                    if checks(opp_pieces, pieces, opp_player, (rank + i), (file - i), "closed")[0]:
                        return True
            if rank - i >= 0 and file + i < 8 and check_dir == "down_right":
                if board[rank - i][file + i] == "X":
                    if checks(pieces, opp_pieces, player, (rank - i), (file + i), "open")[0]:
                        return True
                if board[rank - i][file + i] != "X":
                    if checks(opp_pieces, pieces, opp_player, (rank - i), (file + i), "closed")[0]:
                        return True

    if check_dir == "up" or check_dir == "down" or check_dir == "right" or check_dir == "left":
        for i in range(1, size):
            if rank + i < 8 and check_dir == "up":
                if board[rank + i][file] == "X":
                    if checks(pieces, opp_pieces, player, (rank + i), file, "open")[0]:
                        return True
                if board[rank + i][file] != "X":
                    if checks(opp_pieces, pieces, opp_player, (rank + i), file, "closed")[0]:
                        return True
            if rank - i >= 0 and check_dir == "down":
                if board[rank - i][file] != "X":
                    if board[rank - i][file] == "X":
                        if checks(pieces, opp_pieces, player, (rank - i), file, "open")[0]:
                            return True
                    if board[rank - i][file] != "X":
                        if checks(opp_pieces, pieces, opp_player, (rank - i), file, "closed")[0]:
                            return True
            if file + i < 8 and check_dir == "right":
                if board[rank][file + i] == "X":
                    if checks(pieces, opp_pieces, player, rank, (file + i), "open")[0]:
                        return True
                if board[rank][file + i] != "X":
                    if checks(opp_pieces, pieces, opp_player, rank, (file + i), "closed")[0]:
                        return True
            if file - i >= 0 and check_dir == "left":
                if board[rank][file - i] == "X":
                    if checks(pieces, opp_pieces, player, rank, (file - i), "open")[0]:
                        return True
                if board[rank][file - i] != "X":
                    if checks(opp_pieces, pieces, opp_player, rank, (file - i), "closed")[0]:
                        return True

    if check_dir == "knight":
        if rank + 2 < 8:
            if file + 1 < 8:
                if board[rank + 2][file + 1] == opp_pieces[4]:
                    return True
            if file - 1 >= 0:
                if board[rank + 2][file - 1] == opp_pieces[4]:
                    return True
        if rank - 2 >= 0:
            if file + 1 < 8:
                if board[rank - 2][file + 1] == opp_pieces[4]:
                    return True
            if file - 1 >= 0:
                if board[rank - 2][file - 1] == opp_pieces[4]:
                    return True
        if file + 2 < 8:
            if rank + 1 < 8:
                if board[rank + 1][file + 2] == opp_pieces[4]:
                    return True
            if rank - 1 >= 0:
                if board[rank - 1][file + 2] == opp_pieces[4]:
                    return True
        if file - 2 >= 0:
            if rank + 1 < 8:
                if board[rank + 1][file - 2] == opp_pieces[4]:
                    return True
            if rank - 1 >= 0:
                if board[rank - 1][file - 2] == opp_pieces[4]:
                    return True

    return False


def move_knight(start_rank, end_rank, start_file, end_file, piece_to_move, captured, pieces):
    global board, size
    valid = False
    if abs(end_rank - start_rank) == 2:
        if abs(end_file - start_file) == 1:
            valid = True
    if abs(end_file - start_file) == 2:
        if abs(end_rank - start_rank) == 1:
            valid = True

    if valid:
        if captured:
            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = piece_to_move
                return True
            else:
                return False
        else:
            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = piece_to_move
                return True
            else:
                return False
    else:
        return False


def move_bishop(start_rank, end_rank, start_file, end_file, piece_to_move, captured, pieces):
    global board, size
    if abs(end_rank - start_rank) == abs(end_file - start_file):

        # Checks if there is a piece in the path.
        # up-right = ++, down-left = --, up-left = +-, down_right = -+.
        no_block = True
        for i in range(abs(end_rank - start_rank)):
            if end_rank - start_rank > 0 and end_file - start_file > 0:
                if board[start_rank + i][start_file + i] != "X":
                    if board[start_rank + i][start_file + i] == piece_to_move:
                        no_block = True
                    else:
                        no_block = False
            elif end_rank - start_rank < 0 and end_file - start_file < 0:
                if board[start_rank - i][start_file - i] != "X":
                    if board[start_rank - i][start_file - i] == piece_to_move:
                        no_block = True
                    else:
                        no_block = False
            elif end_rank - start_rank > 0 > end_file - start_file:
                if board[start_rank + i][start_file - i] != "X":
                    if board[start_rank + i][start_file - i] == piece_to_move:
                        no_block = True
                    else:
                        no_block = False
            elif end_rank - start_rank < 0 < end_file - start_file:
                if board[start_rank - i][start_file + i] != "X":
                    if board[start_rank - i][start_file + i] == piece_to_move:
                        no_block = True
                    else:
                        no_block = False
        if not no_block:
            return False

        if captured:
            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = piece_to_move
                return True
            else:
                return False
        else:
            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = piece_to_move
                return True
            else:
                return False
    else:
        return False


def move_rook(start_rank, end_rank, start_file, end_file, piece_to_move, captured, pieces):
    global board, size
    if ((abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0) or
            (abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0)):

        # Checks if there is a piece in the path.
        # up = +=, down = -=, right = =+, left = =-
        no_block = True
        if abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0:
            for i in range(abs(end_rank - start_rank)):
                if end_rank - start_rank > 0:
                    if board[start_rank + i][start_file] != "X":
                        if board[start_rank + i][start_file] == piece_to_move:
                            no_block = True
                        else:
                            no_block = False
                else:
                    if board[start_rank - i][start_file] != "X":
                        if board[start_rank - i][start_file] == piece_to_move:
                            no_block = True
                        else:
                            no_block = False
        elif abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0:
            for i in range(abs(end_file - start_file)):
                if end_file - start_file > 0:
                    if board[start_rank][start_file + i] != "X":
                        if board[start_rank][start_file + i] == piece_to_move:
                            no_block = True
                        else:
                            no_block = False
                else:
                    if board[start_rank][start_file - i] != "X":
                        if board[start_rank][start_file - i] == piece_to_move:
                            no_block = True
                        else:
                            no_block = False
        if not no_block:
            return False

        if captured:
            if board[end_rank][end_file] != "X":
                for piece in pieces:
                    if board[end_rank][end_file] == piece:
                        return False
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = piece_to_move
                return True
            else:
                return False
        else:
            if board[end_rank][end_file] == "X":
                board[start_rank][start_file] = "X"
                board[end_rank][end_file] = piece_to_move
                return True
            else:
                return False
    else:
        return False


def move_queen(start_rank, end_rank, start_file, end_file, piece_to_move, captured, pieces):
    if abs(end_rank - start_rank) == abs(end_file - start_file):
        return move_bishop(start_rank, end_rank, start_file, end_file, piece_to_move, captured, pieces)
    elif ((abs(end_rank - start_rank) > 0 and abs(end_file - start_file) == 0) or
          (abs(end_file - start_file) > 0 and abs(end_rank - start_rank) == 0)):
        return move_rook(start_rank, end_rank, start_file, end_file, piece_to_move, captured, pieces)
    else:
        return False


def invalid(message):
    print(message)
    return False


board = []
size = 8
set_up_board(board, size)

letters = ["a", "b", "c", "d", "e", "f", "g", "h"]

player = "white"

w_king_has_moved = False
b_king_has_moved = False

# Displays the board.
show_board(board, size, player, False)

flip_board = input("Enable board flipping? Y or N: ")
if flip_board.upper() == "Y":
    flip_board = True
else:
    flip_board = False

game_is_on = True
while game_is_on:
    value_err = False
    can_show_board = True
    captured = False
    valid = True
    can_breakout = False

    promoted = False
    castled_ks = False
    castled_qs = False

    if player == "white":
        pieces = ["K", "Q", "R", "B", "N", "P"]
        opp_pieces = ["k", "q", "r", "b", "n", "p"]
        opp_player = "black"
    else:
        pieces = ["k", "q", "r", "b", "n", "p"]
        opp_pieces = ["K", "Q", "R", "B", "N", "P"]
        opp_player = "white"

    # Gets a move from the player, which must be in algebraic notation.
    move = input(f"{player.capitalize()} to move: ")
    print()

    if player == "black":
        if move[0] != move[0].lower():
            candidate = move[0].lower()
        else:
            candidate = "x"
    else:
        candidate = move[0]

    # Checks for the piece being moved.
    try:
        for piece in pieces:
            if candidate == piece:
                piece_to_move = piece
                break
            elif piece == pieces[5]:
                piece_to_move = piece
    except IndexError:
        valid = False

    if piece_to_move != pieces[5]:
        if move[0] != move[0].upper():
            valid = False

    if valid:
        # Checks for a promotion (if specified in the move).
        if piece_to_move == pieces[5]:
            if len(move) > 2:
                if move[1] == "x" and len(move) > 4:
                    try:
                        promotion = move[5].upper()
                    except IndexError:
                        promotion = move[4].upper()
                elif move[1] != "x":
                    try:
                        promotion = move[2].upper()
                    except IndexError:
                        promotion = move[3].upper()
                i = -1
                for piece in pieces:
                    i += 1
                    if 1 <= i <= 4:
                        if promotion == piece:
                            promoted = True
            else:
                promotion = None

        # Checks the length of non-promotion moves.
        if not promoted:
            if piece_to_move == pieces[5]:
                if len(move) < 2:
                    valid = False
            else:
                if len(move) < 3:
                    valid = False

    if valid:
        if player == "white":
            if not w_king_has_moved:
                if move == "O-O":
                    castled_ks = True
                    piece_to_move = pieces[0]
                if move == "O-O-O":
                    castled_qs = True
                    piece_to_move = pieces[0]
        else:
            if not b_king_has_moved:
                if move == "O-O":
                    castled_ks = True
                    piece_to_move = pieces[0]
                if move == "O-O-O":
                    castled_qs = True
                    piece_to_move = pieces[0]

    if valid:
        if not castled_ks and not castled_qs:
            # Checks for a capture.
            if move[1] == "x":
                if len(move) == 4 or promoted:
                    captured = True
            else:
                # Checks the length of non-capturing and non-promotion moves.
                if piece_to_move != pieces[5]:
                    if len(move) > 3:
                        valid = False
                elif not promoted:
                    if len(move) > 2:
                        valid = False

            # Checks if the position has a valid number in it.
            try:
                if captured:
                    int(move[3])
                    if int(move[3]) > 8:
                        valid = False
                else:
                    if piece_to_move == pieces[5]:
                        int(move[1])
                        if int(move[1]) > 8:
                            valid = False
                    else:
                        int(move[2])
                        if int(move[2]) > 8:
                            valid = False
            except ValueError:
                valid = False

            # Checks if the position has a valid letter in it.
            if captured:
                if move[2] not in letters:
                    valid = False
            else:
                if piece_to_move == pieces[5]:
                    if move[0] not in letters:
                        valid = False
                else:
                    if move[1] not in letters:
                        valid = False

    # Finds the end pos of a piece w/ or w/o a start pos.
    if valid:
        count = -1
        if not castled_ks and not castled_qs:
            for letter in letters:
                count += 1
                if piece_to_move == pieces[5]:
                    if letter == move[0]:
                        start_file = count
                        if not captured:
                            end_rank = int(move[1]) - 1
                            end_file = start_file
                else:
                    if letter == move[1]:
                        end_file = count
                        end_rank = int(move[2]) - 1

                if captured:
                    if letter == move[2]:
                        end_file = count
                        end_rank = int(move[3]) - 1
        else:
            end_file = None
            end_rank = None

        if captured:
            captured_piece = board[end_rank][end_file]

        # Moves pieces.
        for r in range(size):
            if can_breakout:
                break
            elif piece_to_move == pieces[5]:
                if board[r][start_file] == pieces[5]:
                    valid = move_pawn(r, end_rank, start_file, end_file, piece_to_move, captured, promotion, pieces,
                                      player)
                    if valid:
                        s_rank = r
                        s_file = start_file
                        break
                    elif r == 7:
                        valid = False

            for f in range(size):
                s_rank = r
                s_file = f
                if board[r][f] == pieces[0] and piece_to_move == pieces[0]:
                    valid = move_king(r, end_rank, f, end_file, piece_to_move, captured, castled_ks, castled_qs, pieces)
                    if valid:
                        if player == "white":
                            w_king_has_moved = True
                        else:
                            b_king_has_moved = True
                        can_breakout = True
                        break
                elif board[r][f] == pieces[4] and piece_to_move == pieces[4]:
                    valid = move_knight(r, end_rank, f, end_file, piece_to_move, captured, pieces)
                    if valid:
                        can_breakout = True
                        break
                elif board[r][f] == pieces[3] and piece_to_move == pieces[3]:
                    valid = move_bishop(r, end_rank, f, end_file, piece_to_move, captured, pieces)
                    if valid:
                        can_breakout = True
                        break
                elif board[r][f] == pieces[2] and piece_to_move == pieces[2]:
                    valid = move_rook(r, end_rank, f, end_file, piece_to_move, captured, pieces)
                    if valid:
                        can_breakout = True
                        break
                elif board[r][f] == pieces[1] and piece_to_move == pieces[1]:
                    valid = move_queen(r, end_rank, f, end_file, piece_to_move, captured, pieces)
                    if valid:
                        can_breakout = True
                        break

                if r == 7:
                    valid = False

    if valid:
        r = 0
        for row in board:
            f = 0
            for tile in row:
                if tile == pieces[0]:
                    rank = r
                    file = f
                    break
                f += 1
            r += 1

        checked = checks(pieces, opp_pieces, player, rank, file, "closed")[0]
    else:
        checked = False

    # Checks for illegal moves.
    if not valid:
        can_show_board = invalid("Invalid move!")
    elif checked:
        board[s_rank][s_file] = piece_to_move
        board[end_rank][end_file] = "X"
        if captured:
            board[end_rank][end_file] = captured_piece

        can_show_board = invalid("You are in check!")

    # Displays the board.
    if can_show_board:
        show_board(board, size, player, flip_board)

        r = 0
        for row in board:
            f = 0
            for tile in row:
                if tile == opp_pieces[0]:
                    opp_rank = r
                    opp_file = f
                    break
                f += 1
            r += 1

        opp_checked = checks(opp_pieces, pieces, opp_player, opp_rank, opp_file, "closed")
        opp_check = opp_checked[0]
        if opp_check:
            mate = checkmate(opp_pieces, pieces, opp_player, player, opp_checked[1])
            if mate:
                print(f"Checkmate! {player.capitalize()} wins.")
                game_is_on = False
            else:
                print("Check!")
        if player == "white":
            player = "black"
        else:
            player = "white"
