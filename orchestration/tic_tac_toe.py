def print_board(board):
    """Print the current Tic Tac Toe board."""
    for row in board:
        print(" | ".join(row))
    print()


def check_winner(board, player):
    """Return True if `player` has won, False otherwise."""
    # Check rows and columns
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False


def is_board_full(board):
    """Return True if the board has no empty cells."""
    return all(cell != " " for row in board for cell in row)


def main():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    
    print("Welcome to Tic Tac Toe!")
    print("Player X goes first.")
    while True:
        # Show board
        print_board(board)
        
        # Get player's move
        try:
            row = int(input(f"Player {current_player} 's turn. Enter row (0-2): "))
            col = int(input(f"Enter column (0-2): "))
        except ValueError:
            print("Invalid input. Please enter numbers.")
            continue
        
        # Validate move
        if not (0 <= row < 3 and 0 <= col < 3):
            print("Row/column out of range!")
            continue
        
        board[row][col] = current_player
        
        # Check win/draw after move
        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!\n")
            break
        
        if is_board_full(board):
            print_board(board)
            print("It's a draw!\n")
            break
        
        # Switch player
        current_player = "O" if current_player == "X" else "X"
    
    print(f"Final board:\n{board}")


if __name__ == "__main__":
    main()
