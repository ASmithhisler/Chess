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
                        move_list[i] = f"{pos[0].upper()}{pos[idx - 2]}{letters[pos[idx - 1] - 1]}x{letters[pos[4] - 1]}{pos[3]}"
                else:
                    if idx == 1:
                        move_list[i] = f"{pos[0].upper()}{pos[idx]}{letters[pos[4] - 1]}{pos[3]}"
                    if idx == 2:
                        move_list[i] = f"{pos[0].upper()}{letters[pos[idx] - 1]}{letters[pos[4] - 1]}{pos[3]}"
                    if idx == 3:
                        move_list[i] = f"{pos[0].upper()}{pos[idx - 2]}{letters[pos[idx - 1] - 1]}{letters[pos[4] - 1]}{pos[3]}"

    return move_list


def show_board(board, size, letters, color):
    # if color == "white":
    #     pass
    # else:
    #     for r in range(size):
    #         print(f"[{r + 1}] {board[r]}")
    for r in range(size, 0, -1):
        print(f"[{r}] {board[r - 1]}")
    letter_string = "[+]"
    for letter in letters:
        letter_string += f"  [{letter}]"
    print(letter_string)


board = []
size = 8
set_up_board(board, size)

letters = ["a", "b", "c", "d", "e", "f", "g", "h"]
color = "white"

castle_ks = [[True, True], [True, True]]
castle_qs = [[True, True], [True, True]]
en_passant = [False]

operators = {
    "+": operator.add,
    "-": operator.sub,
}

# Displays the board.
show_board(board, size, letters, color)

game_is_on = True
while game_is_on:
    if color == "white":
        pieces = ["P", "N", "B", "R", "Q", "K"]
        king_idx = 0
        sign = "+"
    else:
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
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[4]])
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=R")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[3]])
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=B")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[2]])
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=N")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[1]])
                if operators[sign](piece[1], 1) > 0 and color == "black":
                    if piece[1] - 1 != 1:
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], ""])
                    else:
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=Q")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[4]])
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=R")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[3]])
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=B")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[2]])
                        legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 1)}=N")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2], pieces[1]])
                if piece[1] == 2 and color == "white":
                    legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 2)}")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 2), piece[2], ""])
                if piece[1] == 7 and color == "black":
                    legal_moves.append(f"{letters[piece[2] - 1]}{operators[sign](piece[1], 2)}")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 2), piece[2], ""])

            # Captures
            if [operators[sign](piece[1], 1), piece[2] + 1] in opp_squares:
                if color == "white" and piece[1] + 1 == 8 or color == "black" and piece[1] - 1 == 1:
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=Q")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[4]])
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=R")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[3]])
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=B")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[2]])
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}=N")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, pieces[1]])
                else:
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)}")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, ""])
            if [operators[sign](piece[1], 1), piece[2] - 1] in opp_squares:
                if color == "white" and piece[1] + 1 == 8 or color == "black" and piece[1] - 1 == 1:
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=Q")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[4]])
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=R")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[3]])
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=B")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[2]])
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}=N")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, pieces[1]])
                else:
                    legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)}")
                    positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, ""])

            # En Passant
            if en_passant[0]:
                if en_passant[1] == piece[1] and en_passant[3] == piece[2]:
                    if en_passant[2] + 1 == piece[2]:
                        legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2] - 2]}{operators[sign](piece[1], 1)} ep")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] - 1, "en_passant"])
                    if en_passant[2] - 1 == piece[2]:
                        legal_moves.append(f"{letters[piece[2] - 1]}x{letters[piece[2]]}{operators[sign](piece[1], 1)} ep")
                        positions.append([piece[0], piece[1], piece[2], operators[sign](piece[1], 1), piece[2] + 1, "en_passant"])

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
            if piece[1] + 1 <= 8 and piece[2] - 1 > 0:
                if [piece[1] + 1, piece[2] - 1] not in occ_squares:
                    legal_moves.append(f"{piece[0].upper()}{letters[piece[2] - 2]}{piece[1] + 1}")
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

    move = input(f"{color.capitalize()} to move: ")
    print()
    if move in legal_moves:
        idx = 0
        for legal_move in legal_moves:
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
                if positions[idx][5] == "en_passant":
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
                    if color == "white" and positions[idx][1] == 1 or color == "black" and positions[idx][1] == 8:
                        castle_qs[king_idx][1] = False
                if positions[idx][2] == 8:
                    if color == "white" and positions[idx][1] == 1 or color == "black" and positions[idx][1] == 8:
                        castle_ks[king_idx][1] = False

        # if color == "white":
        #     color = "black"
        # else:
        #     color = "white"

        show_board(board, size, letters, color)
    else:
        print("Illegal move!")
        print(f"Legal Moves: {legal_moves}")
