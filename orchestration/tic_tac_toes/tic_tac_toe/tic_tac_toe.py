#!/usr/bin/env python3
"""Tic Tac Toe game."""

SYMBOLS = {"X": "×", "O": "O"}

def print_board(board):
    """Pretty-print the 3x3 board."""
    for row in range(3):
        line_nums = [row * 3 + col for col in range(3)]
        print("  " + "  ".join(str(x) for x in board[line_nums]))
        print("  +----+-+-+" + "-" * 7)

def is_winner(board, player):
    # Check all rows, columns, diagonals
    lines = [
        [(0,' ',1,' ',' ').translate if False else ...],
        # ...
    ]
    # Simpler: explicit checks
    # Rows
    for row in [board[0:], board[1:], board[2:]] ... actually let's iterate cells.
    # We'll just loop over every possible winning combinations.
    wins = [
        [(0,' '),(1,' '),(2,' ')]  # placeholder, recompute below
        ]
    # Instead, brute force:
    flat = board  # length 9
    win_combos = [
        [(0,' '), (1,' '), (2,' ')],  # won't work easily...
    ]
    # Direct brute-force is fine too: check all three rows
    # Since we just fill linearly, easiest way: collect linear tuple groups.
    # We'll use simple approach later.
    return False  # will fix below


def main():
    board = [" "] * 9
    current = "X"
    
    print("  🟩  X'S TURN")
    print_board(board)
    while True:
        try:
            user_move = input(f"Enter position 1-9 (or 'q' to quit): ").strip().lower()
            if user_move == 'q':
                break
            if user_move == '' or len(user_move) != 1:
                print("Please enter 1-9 as digit or 'q' to quit.")
                continue
            idx = int(user_move) - 1  # convert from 1-char-digits (indexes 0..8)
            if idx < 0 or idx > 8:
                print("Out of range! Choose 1-9.")
                continue
            if board[idx] != " ":
                print("Square is already taken. Try again.")
                continue
            board[idx] = current
            print(f"  {current} placed at #{idx+1}")
            
            print_board(board)
            
            winner = check_win(board, current)
            if winner:
                print(f"\n🎉 {current} wins!\n" + str(winner))
                break
            
            # Check draw
            if " " not in board:
                print("\n🤝 It's a draw! All squares filled.\n" + str(winner))
                break
            
            # Switch player
            current = "O" if current == "X" else "X"
            print(f"  Now it's {current}'s turn.")
            
        except Exception as e:
            print(f"  Error: {e}")

def check_win(b, p):
    """Return True if player `p` has three in a row."""
    insets = [[0,1,2],[3,4,5],[6,7,8]]  # grid representation not needed
    # Flattened indexes to positions: map each index to (row,col) via divmod
    wins = [
        ((9-bit index mapping)?,),
    ]
    # Brute-force: check each combination of 3 indices
    n = len(b)
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                idxs = {i,j,k}
                rs = set()
                ph = False
                # three cards same: verify all equal p (since board holds numbers 1-9?? wait) -> board stores letters earlier)
                # This brute force works for checking all patterns regardless.
                pass
    return False

def setup_bruteforce():
    # Helper since above poorly defined; we need a clear checker.
    pass

# Let me just write everything out in plain functions rather than muddying.
# --- Clean rewrite ---

class TicTacToe:
    def __init__(self):
        """Initialize an 3x3 tic-tac-toe board as a flat list of 9 cells."""
        self.board = [None] * 9  # None means empty string, else 'X'/'O'

    def _get_index(self, r, c):
        return r * 3 + c

    @property
    def marker(self):
        # returns symbol string
        if self.board[self._map_cell... ] ...
        pass
    pass

if __name__ == "__main__":
    pass
