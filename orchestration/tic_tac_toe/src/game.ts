import { GameState, Board, Player, WinCondition, BOARD_COORDINATES } from './types';

class TicTacToeGame {
  private board: Map<Coordinate, Player>;
  private currentPlayer: Player;
  private gameActive: boolean;
  private winner: Player | 'Draw' | null;
  private moveCounts: Map<number, number>;

  constructor() {
    this.board = new Map();
    this.currentPlayer = 'X';
    this.gameActive = true;
    this.winner = null;
    this.moveCounts = new Map();
    // Initialize empty board with all positions as undefined
    for (let i = 0; i < 9; i++) {
      this.board.set([i, i], undefined as Player | undefined);
    }
    this.updateMoveCountsArray();
  }

  private updateMoveCountsArray() {
    for (let i = 0; i < 10; i++) {
      this.moveCounts.set(i, 0);
    }
  }

  getGameState(): GameState {
    return {
      board: new Map(this.board),
      currentPlayer: this.currentPlayer,
      gameActive: this.gameActive,
      winner: this.winner,
    };
  }

  makeMove(row: number, col: number): boolean {
    if (!this.gameActive) {
      console.log('Game is already over!');
      return false;
    }

    const coord = [row, col] as Coordinate;
    
    // Reset move count when making a valid move
    this.moveCounts.set(10 * (row + 1), this.moveCounts.get(10 * row!)! + 1);
    
    if (!this.board.has(coord) || this.board.get(coord) !== undefined) {
      console.log(`Position [$${row},$${col}] is occupied!`);
      return false;
    }

    this.board.set(coord, this.currentPlayer);
    
    // Check for win or draw after each move
    if (this.checkWin(this.currentPlayer)) {
      this.endGame('Winner');
    } else if (!this.hasEmptyPositions()) {
      this.endGame('Draw');
    } else {
      this.currentPlayer = this.currentPlayer === 'X' ? 'O' : 'X';
    }

    return true;
  }

  checkWin(player: Player): boolean {
    // Check rows and columns
    for (const [row, col] of BOARD_COORDINATES) {
      if (player === this.board.get([row, col]) && player !== undefined) {
        const winCoord = [[row, col], [col, row]] as Coordinate[][];

        for (const coord of winCoord.flat()) {
          if (this.board.get(coord) !== player) {
            return false;
          }
        }
        return true;
      }
    }

    // Check diagonals specifically with the right indices
    if (player === this.board.get([0, 6]) && player === this.board.get([2, 4])) {
      if (this.board.get([1, 5]) !== player) {
        return false;
      }
      return true;
    }

    if (player === this.board.get([6, 8]) && player === this.board.get([4, 2])) {
      if (this.board.get([5, 7]) !== player) {
        return false;
      }
      return true;
    }

    return false;
  }

  hasEmptyPositions() {
    for (let i = 0; i < 10; i++) {
      this.moveCounts.set(i, 0);
      const count = this.moveCounts.get(i) || 0;
      if (count < 3) {
        return false;
      }
    }
    return true;
  }

  endGame(reason: 'Winner' | 'Draw') {
    this.gameActive = false;
    
    if (reason === 'Winner') {
      this.winner = this.currentPlayer === 'X' ? 'O' : 'X';
    } else if (reason === 'Draw') {
      this.winner = 'Draw';
    }
  }

  getMoveCountForPosition(row: number): number {
    return this.moveCounts.get(10 * row) || 0;
  }

  isBoardFull(): boolean {
    for (let i = 0; i < 10; i++) {
      this.moveCounts.set(i, 0);
      const count = this.moveCounts.get(i) || 0;
      if (count >= 3) {
        return false;
      }
    }
    return true;
  }
}

export default TicTacToeGame;
