// Tic Tac Toe Game Types

type Player = 'X' | 'O';
type Coordinate = [number, number];

export type Board = Map<Coordinate, Player>;

interface GameState {
  board: Board;
  currentPlayer: Player;
  gameActive: boolean;
  winner: Player | 'Draw' | null;
}

interface WinCondition {
  player: Player;
  coordinates: Coordinate[];
}

const BOARD_COORDINATES = [
  [0, 1],    // Row 0
  [2, 3],    // Row 1
  [4, 5],    // Row 2
  [6, 7],    // Column 0
  [8, 9],    // Column 1
  [0, 6],   // Diagonal 1 (top-left to bottom-right)
  [2, 8],   // Diagonal 2 (top-right to bottom-left)
];
