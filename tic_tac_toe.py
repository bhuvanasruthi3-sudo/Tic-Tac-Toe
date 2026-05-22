"""Two-player Tic-Tac-Toe (X and O) in the terminal."""

WIN_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def empty_board():
    return [" "] * 9


def print_board(board):
    print()
    for row in range(3):
        cells = board[row * 3 : row * 3 + 3]
        print(" " + " | ".join(cells))
        if row < 2:
            print("---+---+---")
    print()


def print_positions():
    print("Cell positions (use 1-9):")
    for row in range(3):
        nums = [str(row * 3 + col + 1) for col in range(3)]
        print(" " + " | ".join(nums))
        if row < 2:
            print("---+---+---")
    print()


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def board_full(board):
    return " " not in board


def parse_move(raw, board):
    raw = raw.strip()
    if not raw.isdigit():
        return None, "Enter a number from 1 to 9."
    pos = int(raw) - 1
    if pos < 0 or pos > 8:
        return None, "Pick a cell between 1 and 9."
    if board[pos] != " ":
        return None, "That cell is already taken."
    return pos, None


def play():
    board = empty_board()
    current = "X"

    print("=" * 32)
    print("   TIC-TAC-TOE (X and O)")
    print("=" * 32)
    print_positions()

    while True:
        print_board(board)
        move_input = input(f"Player {current}, choose a cell (1-9): ")
        pos, err = parse_move(move_input, board)
        if err:
            print(err)
            continue

        board[pos] = current
        win = winner(board)
        if win:
            print_board(board)
            print(f"Player {win} wins!")
            break
        if board_full(board):
            print_board(board)
            print("It's a draw!")
            break

        current = "O" if current == "X" else "X"

    again = input("Play again? (y/n): ").strip().lower()
    if again in ("y", "yes"):
        print()
        play()


if __name__ == "__main__":
    try:
        play()
    except KeyboardInterrupt:
        print("\nGame cancelled. Goodbye!")
