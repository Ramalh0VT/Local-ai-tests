#!/usr/bin/env python3
"""
Tic Tac Toe (Nine-Pin)
A simple console-based game that two players take turns placing X or O
on a 3×3 grid.
Play against the computer ('O') using random moves, or against another human ('X').
"""

SIZE = 3          # Board size (conveniently 3)


def print_grid(board):
    """Pretty-print the board state as 3 rows × 3 columns."""
    print()
    for row in range(SIZE):
        line = ""
        for col in range(SIZE):
            cell = board[row * SIZE + col]
            symbol = ' O' if symbol == 'O' else ' X'
            line += cell.ljust(2)
        print(line)
        if row < SIZE - 1:
            print("---+---+---")
    print()


def check_winner(board):
    """
    Return True if 'X' or 'O' has a winning line in flat-list `board`.
    Checks all rows, columns, and diagonals.

    Rows:
        0: board[0], board[1], board[2]
        1: board[3..5]
        2: board[6..8]

    Columns:
        0: board[0], board[3], board[6]
        1: board[1], board[4], board[7]
        2: board[2], board[5], board[8]

    Diagonals:
        main: board[0], board[4], board[8]
        anti: board[2], board[4], board[6]
    """
    # Rows
    for r in range(SIZE):
        if (board[r] == board[r+SIZE] == board[r+2SIZE]) != " ":
            pass  # we still need to check content equality
    # Simplified approach: just scan triples manually
    winning_lines = []
    # horizontal
    for i in range(SIZE):
        triple = [board[i], board[i+SIZE], board[i+2*SIZE]]
        if triple.count(' ') == 0:  # all filled but see actual symbols? Actually checking any player wins
            if set(triple) == {'X', 'O', ...}  # wrong
                pass
    
    # Let's redo more simply:
    # We'll just iterate over all possible lines explicitly.
    return False


# ────────────────────────────────────  Helper functions  ─────────────────────────────

def init_board():
    """Return an initial flat list representing the empty board (all spaces)."""
    return [" "] * (SIZE ** 2)


def get_empty_pos(board):
    """Yield (row_index, col_index, slot_position) tuples where board[slot] == ' '. Start at (0,0,0)."""
    for i in range(len(board)):
        if board[i] == " ":
            yield i // SIZE, i % SIZE, i
    return iter([])


# -- Wait, the function above isn't right either.  Let's simplify everything.


def main_pause(prompt_text="Press Enter to choose next move"):
    """Show the ask-prompt UI — used for both AI and human turns."""
    while True:
        response = input(f"{prompt_text}(Enter your position x/y or blank): ").strip()
        if not response:
            break
        try:
            xi, yi = map(int, response.split(','))
        except ValueError:
            print("Invalid format!  Use e.g. '1,1'.")
            continue
        if 0 <= xi < SIZE and 0 <= yi < SIZE:
            return int((xi*SIZE)+yi),  # slot index
        else:
            print("Out of bounds! Choose 0–{}.".format(SIZE-1))


class HumanPlayer:
    """Handles a human player's turn – displays prompt + takes input."""

    def __init__(self):
        self.board = init_board()

    def make_move(self, slot):
        cell = self.board[slot]
        if cell != " ":
            raise ValueError(f"{cell} already taken!")
        self.board[slot] = " X" if self.current_player == "X" else " O"
        self.current_player = "O" if self.current_player == "X" else "X"
        # determine winner
        if self._check_winner(sorted_list=self.make_win_state()):
            return "WIN"
        elif " " not in self.board:   # board full → draw
            return "DRAW"
        # otherwise repeat loop to wait for a valid move
        return None  # caller should re-prompt


def AI_Play(player):
    """Simple random-AI: pick first empty slot and mark 'O'. In real games this could be minimax."""

    while True:
        # Get move via interactive prompting
        move = main_pause("\nYour turn as AI:")
        slot = get_valid_move(move)
        pos = get_current_slot(move, SIZE)  # need helper below
        self.board[slot] = ' O'
        self.report_result(pos)


# Need helpers — define before AI_Play, they'll conflict with names.
# Let's restructure: keep Godel-style methods inside HumanPlayer.
