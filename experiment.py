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


def show_board(board, size, letters, color):
    if color == "white":
        for r in range(size, 0, -1):
            print(f"[{r}] {board[r - 1]}")
    else:
        for r in range(size):
            print(f"[{r + 1}] {board[r]}")
    letter_string = "[+]"
    for letter in letters:
        letter_string += f"  [{letter}]"
    print(letter_string)


board = []
size = 8
set_up_board(board, size)

letters = ["a", "b", "c", "d", "e", "f", "g", "h"]
color = "white"

# Displays the board.
show_board(board, size, letters, color)

game_is_on = True
while game_is_on:
    if color == "white":
        pieces = ["P", "N", "B", "R", "Q", "K"]
    else:
        pieces = ["p", "n", "b", "r", "q", "k"]

    opp_pieces = []
    for piece in pieces:
        if color == "white":
            opp_pieces.append(piece.lower())
        elif color == "black":
            opp_pieces.append(piece.upper())

    player_squares = []
    opp_squares = []

    curr_pieces = []
    for row in range(size):
        for col in range(size):
            if board[row][col] in pieces:
                curr_pieces.append([board[row][col], (row + 1), (col + 1)])
                player_squares.append([(row + 1), (col + 1)])

    opp_curr_pieces = []
    for row in range(size):
        for col in range(size):
            if board[row][col] in opp_pieces:
                opp_curr_pieces.append([board[row][col], (row + 1), (col + 1)])
                opp_squares.append([(row + 1), (col + 1)])

    occ_squares = [player_squares, opp_squares]

    legal_moves, positions = [], []
    for piece in curr_pieces:
        if piece[0] == pieces[0]:
            if color == "white":
                if [piece[1] + 1, piece[2]] not in occ_squares:
                    if piece[1] + 1 <= 8:
                        legal_moves.append(f"{letters[piece[2] - 1]}{piece[1] + 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 1, piece[2]])
                    if piece[1] == 2:
                        legal_moves.append(f"{letters[piece[2] - 1]}{piece[1] + 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] + 2, piece[2]])
            else:
                if [piece[1] - 1, piece[2]] not in occ_squares:
                    if piece[1] - 1 > 0:
                        legal_moves.append(f"{letters[piece[2] - 1]}{piece[1] - 1}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 1, piece[2]])
                    if piece[1] == 7:
                        legal_moves.append(f"{letters[piece[2] - 1]}{piece[1] - 2}")
                        positions.append([piece[0], piece[1], piece[2], piece[1] - 2, piece[2]])

    move = input(f"{color.capitalize()} to move: ")
    print()
    if move in legal_moves:
        idx = 0
        for legal_move in legal_moves:
            if move == legal_move:
                break
            idx += 1

        board[positions[idx][1] - 1][positions[idx][2] - 1] = "X"
        board[positions[idx][3] - 1][positions[idx][4] - 1] = positions[idx][0]
        show_board(board, size, letters, color)

        if color == "white":
            color = "black"
        else:
            color = "white"
    else:
        print("Invalid move!")


