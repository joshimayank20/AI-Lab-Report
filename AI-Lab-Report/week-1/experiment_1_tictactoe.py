"""
Experiment 1(a) - Week 1 : Tic-Tac-Toe Game
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To implement a two-player Tic-Tac-Toe game that validates moves, detects
wins and draws, and can start either from an empty board or from a given
partially played position.

Algorithm
---------
1. Initialise a 3 x 3 board (empty or from a given position); X plays first.
2. Display the board and ask the current player for a free cell (1-9).
3. Reject invalid input (not a number, out of range, or occupied cell).
4. Place the symbol, display the board and check the 3 rows, 3 columns
   and 2 diagonals for three identical symbols -> that player wins.
5. If no empty cell is left the game is a draw.
6. Otherwise switch the player (X <-> O) and repeat from step 2.
"""

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]
SAMPLE_POSITION = ["O", " ", "X", "X", " ", " ", "X", "O", "O"]


def display_board(board):
    """Print the board as a 3 x 3 grid."""
    line = "-------------"
    print(line)
    for row in range(0, 9, 3):
        print(f"| {board[row]} | {board[row + 1]} | {board[row + 2]} |")
        print(line)


def has_won(board, player):
    """Return True if `player` occupies any complete line."""
    return any(all(board[i] == player for i in line) for line in WIN_LINES)


def is_draw(board):
    """Return True when the board has no empty cell."""
    return " " not in board


def read_move(board, player):
    """Keep asking until the player enters a free cell number 1-9."""
    while True:
        text = input(f"Player {player}, enter your move (1-9): ")
        try:
            cell = int(text) - 1
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if 0 <= cell < 9 and board[cell] == " ":
            return cell
        print("Invalid move. Try again.")


def play_game(board=None, player="X"):
    """Run the game loop until somebody wins or the board is full."""
    board = list(board) if board else [" "] * 9
    print("Tic-Tac-Toe")
    display_board(board)
    while True:
        board[read_move(board, player)] = player
        display_board(board)
        if has_won(board, player):
            print(f"Player {player} wins!")
            return player
        if is_draw(board):
            print("It's a draw!")
            return None
        player = "O" if player == "X" else "X"


def main():
    print("1. New game (empty board)")
    print("2. Start from the sample position")
    choice = input("Enter your choice (1/2): ").strip()
    start = SAMPLE_POSITION if choice == "2" else None
    play_game(start)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
