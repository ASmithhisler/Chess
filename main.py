import operator


def set_up_board(board, size):
    # Sets up the board dimensions.
    for row in range(size):
        rows = []
        for col in range(size):
            rows.append("X")
        board.append(rows)

    # Sets up the pieces for the start of the game.
    for row in range(size):
        for col in range(size):
            if row == 0:
                if col == 0 or col == 7:
                    board[row][col] = "R"
                if col == 1 or col == 6:
                    board[row][col] = "N"
                if col == 2 or col == 5:
                    board[row][col] = "B"
                if col == 3:
                    board[row][col] = "Q"
                if col == 4:
                    board[row][col] = "K"
            elif row == 1:
                board[row][col] = "P"
            elif row == 6:
                board[row][col] = "p"
            elif row == 7:
                if col == 0 or col == 7:
                    board[row][col] = "r"
                if col == 1 or col == 6:
                    board[row][col] = "n"
                if col == 2 or col == 5:
                    board[row][col] = "b"
                if col == 3:
                    board[row][col] = "q"
                if col == 4:
                    board[row][col] = "k"


def check_for_duplicates(move_list, idx):
    seen, duplicates = set(), set()
    for legal_move in move_list:
        if legal_move in seen:
            duplicates.add(legal_move)
        else:
            seen.add(legal_move)

    if list(duplicates):
        for i, legal_move in enumerate(move_list):
            if legal_move in duplicates:
                pos = positions[i]
                if "x" in list(legal_move):
                    if idx == 1:
                        move_list[i] = f"{pos[0].upper()}{pos[idx]}x{letters[pos[4] - 1]}{pos[3]}"
                    if idx == 2:
                        move_list[i] = f"{pos[0].upper()}{letters[pos[idx] - 1]}x{letters[pos[4] - 1]}{pos[3]}"
                    if idx == 3:
                        move_list[
                            i] = f"{pos[0].upper()}{pos[idx - 2]}{letters[pos[idx - 1] - 1]}x{letters[pos[4] - 1]}{pos[3]}"
                else:
                    if idx == 1:
                        move_list[i] = f"{pos[0].upper()}{pos[idx]}{letters[pos[4] - 1]}{pos[3]}"
                    if idx == 2:
                        move_list[i] = f"{pos[0].upper()}{letters[pos[idx] - 1]}{letters[pos[4] - 1]}{pos[3]}"
                    if idx == 3:
                        move_list[
                            i] = f"{pos[0].upper()}{pos[idx - 2]}{letters[pos[idx - 1] - 1]}{letters[pos[4] - 1]}{pos[3]}"

    return move_list


def checks(rank, file, legal_moves, pieces, idx_to_del, checked_squares):
    danger_piece = [rank, file]
    for idx, legal_move in enumerate(legal_moves):
        pos = positions[idx]
        if pos[0] == pieces[5]:
            if legal_move == "O-O" or legal_move == "O-O-O":
                idx_to_del.append(idx)
        else:
            if pos[3] != danger_piece[0] or pos[4] != danger_piece[1]:
                if [pos[3], pos[4]] not in checked_squares:
                    idx_to_del.append(idx)
    return idx_to_del


def check_king_safety(pos, opp_pieces, opp_squares, color):
    blk_u, blk_ur, blk_r, blk_dr, blk_d, blk_dl, blk_l, blk_ul = False, False, False, False, False, False, False, False
    for k in range(1, size):
        if pos[3] + k <= 8:
            rank, file = pos[3] + k, pos[4]
            if [rank, file] in opp_squares and not blk_u:
                if board[rank - 1][file - 1] == opp_pieces[3] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "u"]
                else:
                    blk_u = True
        if pos[3] + k <= 8 and pos[4] + k <= 8:
            rank, file = pos[3] + k, pos[4] + k
            if [rank, file] in opp_squares and not blk_ur:
                if board[rank - 1][file - 1] == opp_pieces[2] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "ur"]
                else:
                    blk_ur = True
        if pos[4] + k <= 8:
            rank, file = pos[3], pos[4] + k
            if [rank, file] in opp_squares and not blk_r:
                if board[rank - 1][file - 1] == opp_pieces[3] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "r"]
                else:
                    blk_r = True
        if pos[3] - k > 0 and pos[4] + k <= 8:
            rank, file = pos[3] - k, pos[4] + k
            if [rank, file] in opp_squares and not blk_dr:
                if board[rank - 1][file - 1] == opp_pieces[2] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "dr"]
                else:
                    blk_dr = True
        if pos[3] - k > 0:
            rank, file = pos[3] - k, pos[4]
            if [rank, file] in opp_squares and not blk_d:
                if board[rank - 1][file - 1] == opp_pieces[3] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "d"]
                else:
                    blk_d = True
        if pos[3] - k > 0 and pos[4] - k > 0:
            rank, file = pos[3] - k, pos[4] - k
            if [rank, file] in opp_squares and not blk_dl:
                if board[rank - 1][file - 1] == opp_pieces[2] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "dl"]
                else:
                    blk_dl = True
        if pos[4] - k > 0:
            rank, file = pos[3], pos[4] - k
            if [rank, file] in opp_squares and not blk_l:
                if board[rank - 1][file - 1] == opp_pieces[3] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "l"]
                else:
                    blk_l = True
        if pos[3] + k <= 8 and pos[4] - k > 0:
            rank, file = pos[3] + k, pos[4] - k
            if [rank, file] in opp_squares and not blk_ul:
                if board[rank - 1][file - 1] == opp_pieces[2] or \
                        board[rank - 1][file - 1] == opp_pieces[4]:
                    return [True, "ul"]
                else:
                    blk_ul = True

    if color == "white":
        if pos[3] + 1 <= 8 and pos[4] + 1 <= 8:
            if board[pos[3]][pos[4]] == opp_pieces[0]:
                return [True, "ur"]
        if pos[3] + 1 <= 8 and pos[4] - 1 > 0:
            if board[pos[3]][pos[4] - 2] == opp_pieces[0]:
                return [True, "ul"]
    if color == "black":
        if pos[3] - 1 > 0 and pos[4] + 1 <= 8:
            if board[pos[3] - 2][pos[4]] == opp_pieces[0]:
                return [True, "dr"]
        if pos[3] - 1 > 0 and pos[4] - 1 > 0:
            if board[pos[3] - 2][pos[4] - 2] == opp_pieces[0]:
                return [True, "dl"]

    if pos[3] + 2 <= 8:
        if pos[4] + 1 <= 8:
            if board[pos[3] + 1][pos[4]] == opp_pieces[1]:
                return [True, "kn", "ur"]
        if pos[4] - 1 > 0:
            if board[pos[3] + 1][pos[4] - 2] == opp_pieces[1]:
                return [True, "kn", "ul"]
    if pos[4] + 2 <= 8:
        if pos[3] + 1 <= 8:
            if board[pos[3]][pos[4] + 1] == opp_pieces[1]:
                return [True, "kn", "ru"]
        if pos[3] - 1 > 0:
            if board[pos[3] - 2][pos[4] + 1] == opp_pieces[1]:
                return [True, "kn", "rd"]
    if pos[3] - 2 > 0:
        if pos[4] + 1 <= 8:
            if board[pos[3] - 3][pos[4]] == opp_pieces[1]:
                return [True, "kn", "dr"]
        if pos[4] - 1 > 0:
            if board[pos[3] - 3][pos[4] - 2] == opp_pieces[1]:
                return [True, "kn", "dl"]
    if pos[4] - 2 > 0:
        if pos[3] + 1 <= 8:
            if board[pos[3]][pos[4] - 3] == opp_pieces[1]:
                return [True, "kn", "lu"]
        if pos[3] - 1 > 0:
            if board[pos[3] - 2][pos[4] - 3] == opp_pieces[1]:
                return [True, "kn", "ld"]

    if pos[3] + 1 <= 8:
        if board[pos[3]][pos[4] - 1] == opp_pieces[5]:
            return [True, "u"]
    if pos[3] + 1 <= 8 and pos[4] + 1 <= 8:
        if board[pos[3]][pos[4]] == opp_pieces[5]:
            return [True, "ur"]
    if pos[4] + 1 <= 8:
        if board[pos[3] - 1][pos[4]] == opp_pieces[5]:
            return [True, "r"]
    if pos[3] - 1 > 0 and pos[4] + 1 <= 8:
        if board[pos[3] - 2][pos[4]] == opp_pieces[5]:
            return [True, "dr"]
    if pos[3] - 1 > 0:
        if board[pos[3] - 2][pos[4] - 1] == opp_pieces[5]:
            return [True, "d"]
    if pos[3] - 1 > 0 and pos[4] - 1 > 0:
        if board[pos[3] - 2][pos[4] - 2] == opp_pieces[5]:
            return [True, "dl"]
    if pos[4] - 1 > 0:
        if board[pos[3] - 1][pos[4] - 2] == opp_pieces[5]:
            return [True, "l"]
    if pos[3] + 1 <= 8 and pos[4] - 1 > 0:
        if board[pos[3]][pos[4] - 2] == opp_pieces[5]:
            return [True, "ul"]

    return [False, None]


def show_board(board, size, letters, color, icons, all_pieces):
    if color == "white":
        for row in range(size, 0, -1):
            row_string = f"({row}) "
            for col in range(size):
                if board[row - 1][col] in all_pieces[0]:
                    for idx, piece in enumerate(all_pieces[0]):
                        if board[row - 1][col] == piece:
                            icon_idx = [0, idx]
                    row_string += f"[{icons[icon_idx[0]][icon_idx[1]]}] "
                elif board[row - 1][col] in all_pieces[1]:
                    for idx, piece in enumerate(all_pieces[1]):
                        if board[row - 1][col] == piece:
                            icon_idx = [1, idx]
                    row_string += f"[{icons[icon_idx[0]][icon_idx[1]]}] "
                else:
                    row_string += f"[X] "
            print(row_string)
        letter_string = "(+) "
        for letter in letters:
            letter_string += f"({letter}) "
        print(letter_string)
    else:
        for row in range(size):
            row_string = f"({row + 1}) "
            for col in range(size, 0, -1):
                if board[row][col - 1] in all_pieces[0]:
                    for idx, piece in enumerate(all_pieces[0]):
                        if board[row][col - 1] == piece:
                            icon_idx = [0, idx]
                    row_string += f"[{icons[icon_idx[0]][icon_idx[1]]}] "
                elif board[row][col - 1] in all_pieces[1]:
                    for idx, piece in enumerate(all_pieces[1]):
                        if board[row][col - 1] == piece:
                            icon_idx = [1, idx]
                    row_string += f"[{icons[icon_idx[0]][icon_idx[1]]}] "
                else:
                    row_string += f"[X] "
            print(row_string)
        letter_string = "(+) "
        for letter in letters[::-1]:
            letter_string += f"({letter}) "
        print(letter_string)


board = []
size = 8
set_up_board(board, size)

prev_pos = []
letters = ["a", "b", "c", "d", "e", "f", "g", "h"]
color = "white"

castle_ks = [[True, True], [True, True]]
castle_qs = [[True, True], [True, True]]
en_passant = [False]

operators = {
    "+": operator.add,
    "-": operator.sub,
}

all_pieces = [["P", "N", "B", "R", "Q", "K"], ["p", "n", "b", "r", "q", "k"]]
icons = [["♟", "♞", "♝", "♜", "♛", "♚"], ["♙", "♘", "♗", "♖", "♕", "♔"]]

# Displays the board.
show_board(board, size, letters, color, icons, all_pieces)

game_is_on = True
while game_is_on:
    if color == "white":
        opp_color = "black"
        pieces = ["P", "N", "B", "R", "Q", "K"]
        king_idx = 0
        sign = "+"
    else:
        opp_color = "white"
        pieces = ["p", "n", "b", "r", "q", "k"]
        king_idx = 1
        sign = "-"

    opp_pieces = []
    for piece in pieces:
        if color == "white":
            opp_pieces.append(piece.lower())
        elif color == "black":
            opp_pieces.append(piece.upper())

    occ_squares = []
    player_squares = []
    opp_squares = []

    curr_pieces = []
    for row in range(size):
        for col in range(size):
            if board[row][col] in pieces:
                curr_pieces.append([board[row][col], (row + 1), (col + 1)])
                player_squares.append([(row + 1), (col + 1)])
                occ_squares.append([(row + 1), (col + 1)])

    opp_curr_pieces = []
    for row in range(size):
        for col in range(size):
            if board[row][col] in opp_pieces:
                opp_curr_pieces.append([board[row][col], (row + 1), (col + 1)])
                opp_squares.append([(row + 1), (col + 1)])
                occ_squares.append([(row + 1), (col + 1)])

    material_list, opp_material_list = [], []
    for p in curr_pieces:
        material_list.append(p[0])
    for p in opp_curr_pieces:
        opp_material_list.append(p[0])

    wht_insufficient = False
    if pieces[0] not in material_list and pieces[3] not in material_list and pieces[4] not in material_list:
        if material_list.count(pieces[2]) < 2 and material_list.count(pieces[1]) == 0:
            wht_insufficient = True
        if material_list.count(pieces[1]) < 3 and material_list.count(pieces[2]) == 0:
            if len(opp_material_list) == 1 or material_list.count(pieces[1]) < 2:
                wht_insufficient = True

    blk_insufficient = False
    if opp_pieces[0] not in opp_material_list and opp_pieces[3] not in opp_material_list and opp_pieces[
        4] not in opp_material_list:
        if opp_material_list.count(opp_pieces[2]) < 2 and opp_material_list.count(opp_pieces[1]) == 0:
            blk_insufficient = True
        if opp_material_list.count(opp_pieces[1]) < 3 and opp_material_list.count(opp_pieces[2]) == 0:
            if len(material_list) == 1 or opp_material_list.count(opp_pieces[1]) < 2:
                blk_insufficient = True

    if not wht_insufficient and not blk_insufficient:
        legal_moves, positions = [], []
        for piece in curr_pieces:
            # (Pawns)
            if piece[0] == pieces[0]:
                # Moves
                if [operators[sign](piece[1], 1), piece[2]] not in occ_squares:
                    if operators[sign](piece[1], 1) <= 8 and color == "white":
                        if piece[1] + 1 != 8:
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}")
                            positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], ""])
                        else:
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=Q")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[4]])
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=R")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[3]])
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=B")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[2]])
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=N")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[1]])
                    if operators[sign](piece[1], 1) > 0 and color == "black":
                        if piece[1] - 1 != 1:
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}")
                            positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], ""])
                        else:
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=Q")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[4]])
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=R")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[3]])
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=B")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[2]])
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=N")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[1]])
                    if [operators[sign](piece[1], 2), piece[2]] not in occ_squares:
                        if piece[1] == 2 and color == "white":
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 2)}")
                            positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 2), piece[2], ""])
                        if piece[1] == 7 and color == "black":
                            legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 2)}")
                            positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 2), piece[2], ""])

                # Captures
                if [operators[sign](piece[1], 1), piece[2] + 1] in opp_squares:
                    if color == "white" and piece[1] + 1 == 8 or color == "black" and piece[1] - 1 == 1:
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=Q")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[4]])
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=R")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[3]])
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=B")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[2]])
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=N")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[1]])
                    else:
                        legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, ""])
                if [operators[sign](piece[1], 1), piece[2] - 1] in opp_squares:
                    if color == "white" and piece[1] + 1 == 8 or color == "black" and piece[1] - 1 == 1:
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=Q")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[4]])
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=R")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[3]])
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=B")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[2]])
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=N")
                        positions.append(
                            [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[1]])
                    else:
                        legal_moves.append(
                            f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, ""])

                # En Passant
                if en_passant[0]:
                    if en_passant[1] == piece[1] and en_passant[3] == piece[2]:
                        if en_passant[2] + 1 == piece[2]:
                            legal_moves.append(
                                f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)} ep")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, "ep"])
                        if en_passant[2] - 1 == piece[2]:
                            legal_moves.append(
                                f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)} ep")
                            positions.append(
                                [piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, "ep"])

            # (Knights)
            if piece[0] == pieces[1]:
                # Moves & Captures
                if piece[1] + 2 <= 8 and piece[2] + 1 <= 8:
                    if [piece[1] + 2, piece[2] + 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2]]}{piece[1] + 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 2, piece[2] + 1])
                    if [piece[1] + 2, piece[2] + 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2]]}{piece[1] + 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 2, piece[2] + 1])
                if piece[1] + 2 <= 8 and piece[2] - 1 > 0:
                    if [piece[1] + 2, piece[2] - 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 2]}{piece[1] + 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 2, piece[2] - 1])
                    if [piece[1] + 2, piece[2] - 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 2]}{piece[1] + 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 2, piece[2] - 1])

                if piece[1] - 2 > 0 and piece[2] + 1 <= 8:
                    if [piece[1] - 2, piece[2] + 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2]]}{piece[1] - 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 2, piece[2] + 1])
                    if [piece[1] - 2, piece[2] + 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2]]}{piece[1] - 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 2, piece[2] + 1])
                if piece[1] - 2 > 0 and piece[2] - 1 > 0:
                    if [piece[1] - 2, piece[2] - 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 2]}{piece[1] - 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 2, piece[2] - 1])
                    if [piece[1] - 2, piece[2] - 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 2]}{piece[1] - 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 2, piece[2] - 1])

                if piece[1] + 1 <= 8 and piece[2] + 2 <= 8:
                    if [piece[1] + 1, piece[2] + 2] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] + 1]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] + 2])
                    if [piece[1] + 1, piece[2] + 2] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] + 1]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] + 2])
                if piece[1] - 1 > 0 and piece[2] + 2 <= 8:
                    if [piece[1] - 1, piece[2] + 2] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] + 1]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] + 2])
                    if [piece[1] - 1, piece[2] + 2] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] + 1]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] + 2])

                if piece[1] + 1 <= 8 and piece[2] - 2 > 0:
                    if [piece[1] + 1, piece[2] - 2] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 3]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] - 2])
                    if [piece[1] + 1, piece[2] - 2] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 3]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] - 2])
                if piece[1] - 1 > 0 and piece[2] - 2 > 0:
                    if [piece[1] - 1, piece[2] - 2] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 3]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] - 2])
                    if [piece[1] - 1, piece[2] - 2] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 3]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] - 2])

            # (Bishops) & (Queens)
            if piece[0] == pieces[2] or piece[0] == pieces[4]:
                for i in range(1, size + 1):
                    if piece[1] + i <= 8 and piece[2] + i <= 8:
                        if [piece[1] + i, piece[2] + i] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1 + i]}{piece[1] + i}")
                            positions.append([piece[0], piece[1], piece[2], piece[1] + i, piece[2] + i])
                        else:
                            if [piece[1] + i, piece[2] + i] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1 + i]}{piece[1] + i}")
                                positions.append([piece[0], piece[1], piece[2], piece[1] + i, piece[2] + i])
                            break
                for i in range(1, size + 1):
                    if piece[1] - i > 0 and piece[2] + i <= 8:
                        if [piece[1] - i, piece[2] + i] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1 + i]}{piece[1] - i}")
                            positions.append([piece[0], piece[1], piece[2], piece[1] - i, piece[2] + i])
                        else:
                            if [piece[1] - i, piece[2] + i] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1 + i]}{piece[1] - i}")
                                positions.append([piece[0], piece[1], piece[2], piece[1] - i, piece[2] + i])
                            break
                for i in range(1, size + 1):
                    if piece[1] - i > 0 and piece[2] - i > 0:
                        if [piece[1] - i, piece[2] - i] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1 - i]}{piece[1] - i}")
                            positions.append([piece[0], piece[1], piece[2], piece[1] - i, piece[2] - i])
                        else:
                            if [piece[1] - i, piece[2] - i] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1 - i]}{piece[1] - i}")
                                positions.append([piece[0], piece[1], piece[2], piece[1] - i, piece[2] - i])
                            break
                for i in range(1, size + 1):
                    if piece[1] + i <= 8 and piece[2] - i > 0:
                        if [piece[1] + i, piece[2] - i] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1 - i]}{piece[1] + i}")
                            positions.append([piece[0], piece[1], piece[2], piece[1] + i, piece[2] - i])
                        else:
                            if [piece[1] + i, piece[2] - i] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1 - i]}{piece[1] + i}")
                                positions.append([piece[0], piece[1], piece[2], piece[1] + i, piece[2] - i])
                            break

            # (Rooks) & (Queens)
            if piece[0] == pieces[3] or piece[0] == pieces[4]:
                for i in range(1, size + 1):
                    if piece[1] + i <= 8:
                        if [piece[1] + i, piece[2]] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1]}{piece[1] + i}")
                            positions.append([piece[0], piece[1], piece[2], piece[1] + i, piece[2]])
                        else:
                            if [piece[1] + i, piece[2]] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1]}{piece[1] + i}")
                                positions.append([piece[0], piece[1], piece[2], piece[1] + i, piece[2]])
                            break
                for i in range(1, size + 1):
                    if piece[1] - i > 0:
                        if [piece[1] - i, piece[2]] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1]}{piece[1] - i}")
                            positions.append([piece[0], piece[1], piece[2], piece[1] - i, piece[2]])
                        else:
                            if [piece[1] - i, piece[2]] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1]}{piece[1] - i}")
                                positions.append([piece[0], piece[1], piece[2], piece[1] - i, piece[2]])
                            break
                for i in range(1, size + 1):
                    if piece[2] + i <= 8:
                        if [piece[1], piece[2] + i] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1 + i]}{piece[1]}")
                            positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] + i])
                        else:
                            if [piece[1], piece[2] + i] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1 + i]}{piece[1]}")
                                positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] + i])
                            break
                for i in range(1, size + 1):
                    if piece[2] - i > 0:
                        if [piece[1], piece[2] - i] not in occ_squares:
                            legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1 - i]}{piece[1]}")
                            positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] - i])
                        else:
                            if [piece[1], piece[2] - i] in opp_squares:
                                legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1 - i]}{piece[1]}")
                                positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] - i])
                            break

            # (King)
            if piece[0] == pieces[5]:
                if piece[1] + 1 <= 8:
                    if [piece[1] + 1, piece[2]] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2]])
                    if [piece[1] + 1, piece[2]] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2]])
                if piece[1] + 1 <= 8 and piece[2] + 1 <= 8:
                    if [piece[1] + 1, piece[2] + 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2]]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] + 1])
                    if [piece[1] + 1, piece[2] + 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2]]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] + 1])
                if piece[2] + 1 <= 8:
                    if [piece[1], piece[2] + 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2]]}{piece[1]}")
                        positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] + 1])
                    if [piece[1], piece[2] + 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2]]}{piece[1]}")
                        positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] + 1])
                if piece[1] - 1 > 0 and piece[2] + 1 <= 8:
                    if [piece[1] - 1, piece[2] + 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2]]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] + 1])
                    if [piece[1] - 1, piece[2] + 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2]]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] + 1])
                if piece[1] - 1 > 0:
                    if [piece[1] - 1, piece[2]] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 1]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2]])
                    if [piece[1] - 1, piece[2]] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 1]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2]])
                if piece[1] - 1 > 0 and piece[2] - 1 > 0:
                    if [piece[1] - 1, piece[2] - 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 2]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] - 1])
                    if [piece[1] - 1, piece[2] - 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 2]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2] - 1])
                if piece[2] - 1 > 0:
                    if [piece[1], piece[2] - 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 2]}{piece[1]}")
                        positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] - 1])
                    if [piece[1], piece[2] - 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 2]}{piece[1]}")
                        positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] - 1])
                if piece[1] + 1 <= 8 and piece[2] - 1 > 0:
                    if [piece[1] + 1, piece[2] - 1] not in occ_squares:
                        legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 2]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] - 1])
                    if [piece[1] + 1, piece[2] - 1] in opp_squares:
                        legal_moves.append(f"{piece[0].upper()}x{letters[piece[2] - 2]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2] - 1])

                # Castling
                if castle_ks[king_idx][0] == True and castle_ks[king_idx][1] == True:
                    if [piece[1], piece[2] + 1] not in occ_squares:
                        if [piece[1], piece[2] + 2] not in occ_squares:
                            for pos in curr_pieces:
                                if pos[0] == pieces[3]:
                                    if pos[1] == piece[1] and pos[2] == piece[2] + 3:
                                        legal_moves.append("O-O")
                                        positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] + 2,
                                                          pos[0], pos[1], pos[2], pos[1], pos[2] - 2])
                if castle_qs[king_idx][0] == True and castle_qs[king_idx][1] == True:
                    if [piece[1], piece[2] - 1] not in occ_squares:
                        if [piece[1], piece[2] - 2] not in occ_squares:
                            if [piece[1], piece[2] - 3] not in occ_squares:
                                for pos in curr_pieces:
                                    if pos[0] == pieces[3]:
                                        if pos[1] == piece[1] and pos[2] == piece[2] - 4:
                                            legal_moves.append("O-O-O")
                                            positions.append([piece[0], piece[1], piece[2], piece[1], piece[2] - 2,
                                                              pos[0], pos[1], pos[2], pos[1], pos[2] + 3])

        legal_moves = check_for_duplicates(legal_moves, 1)
        legal_moves = check_for_duplicates(legal_moves, 2)
        legal_moves = check_for_duplicates(legal_moves, 3)

        idx_to_del = []
        for piece in curr_pieces:
            if piece[0] == pieces[5]:
                checked = check_king_safety([piece[0], piece[1], piece[2], piece[1], piece[2]], opp_pieces, opp_squares,
                                            color)
                if checked[0]:
                    print("Check!")
                    checked_squares = []
                    if checked[1] != "kn":
                        for i in range(1, size):
                            if checked[1] == "u" and piece[1] + i <= 8:
                                rank, file = piece[1] + i, piece[2]
                            if checked[1] == "ur" and piece[1] + i <= 8 and piece[2] + i <= 8:
                                rank, file = piece[1] + i, piece[2] + i
                            if checked[1] == "r" and piece[2] + i <= 8:
                                rank, file = piece[1], piece[2] + i
                            if checked[1] == "dr" and piece[1] - i > 0 and piece[2] + i <= 8:
                                rank, file = piece[1] - i, piece[2] + i
                            if checked[1] == "d" and piece[1] - i > 0:
                                rank, file = piece[1] - i, piece[2]
                            if checked[1] == "dl" and piece[1] - i > 0 and piece[2] - i > 0:
                                rank, file = piece[1] - i, piece[2] - i
                            if checked[1] == "l" and piece[2] - i > 0:
                                rank, file = piece[1], piece[2] - i
                            if checked[1] == "ul" and piece[1] + i <= 8 and piece[2] - i > 0:
                                rank, file = piece[1] + i, piece[2] - i

                            if [rank, file] in opp_squares:
                                if checked[1] == "u" or checked[1] == "r" or checked[1] == "d" or checked[1] == "l":
                                    if (board[rank - 1][file - 1] == opp_pieces[3] or
                                            board[rank - 1][file - 1] == opp_pieces[4]):
                                        idx_to_del = checks(rank, file, legal_moves, pieces, idx_to_del,
                                                            checked_squares)
                                elif checked[1] == "ur" or checked[1] == "dr" or checked[1] == "dl" or checked[
                                    1] == "ul":
                                    if (board[rank - 1][file - 1] == opp_pieces[2] or
                                            board[rank - 1][file - 1] == opp_pieces[4]):
                                        idx_to_del = checks(rank, file, legal_moves, pieces, idx_to_del,
                                                            checked_squares)
                                    elif i == 1 and color == "white":
                                        if checked[1] == "ur" or checked[1] == "ul":
                                            if board[rank - 1][file - 1] == opp_pieces[0]:
                                                idx_to_del = checks(rank, file, legal_moves, pieces, idx_to_del,
                                                                    checked_squares)
                                    elif i == 1 and color == "black":
                                        if checked[1] == "dr" or checked[1] == "dl":
                                            if board[rank - 1][file - 1] == opp_pieces[0]:
                                                idx_to_del = checks(rank, file, legal_moves, pieces, idx_to_del,
                                                                    checked_squares)
                            else:
                                checked_squares.append([rank, file])
                    else:
                        if checked[2] == "ur":
                            rank, file = piece[1] + 2, piece[2] + 1
                        if checked[2] == "ul":
                            rank, file = piece[1] + 2, piece[2] - 1
                        if checked[2] == "ru":
                            rank, file = piece[1] + 1, piece[2] + 2
                        if checked[2] == "rd":
                            rank, file = piece[1] - 1, piece[2] + 2
                        if checked[2] == "dr":
                            rank, file = piece[1] - 2, piece[2] + 1
                        if checked[2] == "dl":
                            rank, file = piece[1] - 2, piece[2] - 1
                        if checked[2] == "ld":
                            rank, file = piece[1] - 1, piece[2] - 2
                        if checked[2] == "lu":
                            rank, file = piece[1] + 1, piece[2] - 2

                        danger_piece = [rank, file]
                        for idx, legal_move in enumerate(legal_moves):
                            pos = positions[idx]
                            if pos[0] == pieces[5]:
                                if legal_move == "O-O" or legal_move == "O-O-O":
                                    idx_to_del.append(idx)
                            else:
                                if pos[3] != danger_piece[0] or pos[4] != danger_piece[1]:
                                    idx_to_del.append(idx)

        for idx, legal_move in enumerate(legal_moves):
            if list(legal_move)[0] == "K":
                pos = positions[idx]
                checked = check_king_safety(pos, opp_pieces, opp_squares, color)
                if checked[0]:
                    idx_to_del.append(idx)

        counter = 0
        for index in idx_to_del:
            del legal_moves[index - counter], positions[index - counter]
            counter += 1

        if legal_moves:
            print(f"Legal Moves: {legal_moves}")
            move = input(f"{color.capitalize()} to move: ")
            print()
            if move in legal_moves:
                for idx, legal_move in enumerate(legal_moves):
                    if move == legal_move:
                        break
                    idx += 1

                en_passant = [False]
                move_as_list = list(move)
                if "=" in move_as_list:
                    board[positions[idx][1] - 1][positions[idx][2] - 1] = "X"
                    board[positions[idx][3] - 1][positions[idx][4] - 1] = positions[idx][5]
                elif "O" in move_as_list:
                    castle_ks[king_idx][0], castle_qs[king_idx][0] = False, False
                    board[positions[idx][1] - 1][positions[idx][2] - 1] = "X"
                    board[positions[idx][3] - 1][positions[idx][4] - 1] = positions[idx][0]
                    board[positions[idx][6] - 1][positions[idx][7] - 1] = "X"
                    board[positions[idx][8] - 1][positions[idx][9] - 1] = positions[idx][5]
                else:
                    board[positions[idx][1] - 1][positions[idx][2] - 1] = "X"
                    board[positions[idx][3] - 1][positions[idx][4] - 1] = positions[idx][0]
                    if positions[idx][0] == pieces[0]:
                        if positions[idx][5] == "ep":
                            if color == "white":
                                board[positions[idx][3] - 2][positions[idx][4] - 1] = "X"
                            else:
                                board[positions[idx][3]][positions[idx][4] - 1] = "X"
                        else:
                            if abs(positions[idx][1] - positions[idx][3]) == 2:
                                if positions[idx][4] - 1 > 0:
                                    if board[positions[idx][3] - 1][positions[idx][4] - 2] == opp_pieces[0]:
                                        en_passant = [True, positions[idx][3], positions[idx][4], positions[idx][4] - 1]
                                if positions[idx][4] + 1 <= 8:
                                    if board[positions[idx][3] - 1][positions[idx][4]] == opp_pieces[0]:
                                        en_passant = [True, positions[idx][3], positions[idx][4], positions[idx][4] + 1]
                    if "K" in move_as_list:
                        castle_ks[king_idx][0], castle_qs[king_idx][0] = False, False
                    if "R" in move_as_list:
                        if positions[idx][2] == 1:
                            if color == "white" and positions[idx][1] == 1 or color == "black" and positions[idx][
                                1] == 8:
                                castle_qs[king_idx][1] = False
                        if positions[idx][2] == 8:
                            if color == "white" and positions[idx][1] == 1 or color == "black" and positions[idx][
                                1] == 8:
                                castle_ks[king_idx][1] = False

                if color == "white":
                    color = "black"
                else:
                    color = "white"

                show_board(board, size, letters, color, icons, all_pieces)

                curr_pos = ""
                for row in range(size):
                    for col in range(size):
                        curr_pos += board[row][col]
                prev_pos.append(curr_pos)

                seen, duplicates, threefold = set(), set(), set()
                for bd in prev_pos:
                    if bd in seen:
                        if bd in duplicates:
                            threefold.add(bd)
                        else:
                            duplicates.add(bd)
                    else:
                        seen.add(bd)

                if list(threefold):
                    print("Threefold Repetition! It's a draw!")
                    game_is_on = False
            else:
                print("Illegal move!")
        else:
            checked = [False, None]
            for piece in curr_pieces:
                if piece == pieces[5]:
                    checked = check_king_safety(["K", piece[1], piece[2], piece[1], piece[2]], opp_pieces, opp_squares,
                                                color)

            game_is_on = False
            if checked[0]:
                print(f"Checkmate! {opp_color.capitalize()} wins!")
            else:
                print("Stalemate! It's a draw!")
    else:
        game_is_on = False
        print("Insufficient Material! It's a draw!")
