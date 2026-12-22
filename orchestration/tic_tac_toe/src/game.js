"use strict";
exports.__esModule = true;
var types_1 = require("./types");
var TicTacToeGame = /** @class */ (function () {
    function TicTacToeGame() {
        this.board = new Map();
        this.currentPlayer = 'X';
        this.gameActive = true;
        this.winner = null;
        this.moveCounts = new Map();
        // Initialize empty board with all positions as undefined
        for (var i = 0; i < 9; i++) {
            this.board.set([i, i], undefined);
        }
        this.updateMoveCountsArray();
    }
    TicTacToeGame.prototype.updateMoveCountsArray = function () {
        for (var i = 0; i < 10; i++) {
            this.moveCounts.set(i, 0);
        }
    };
    TicTacToeGame.prototype.getGameState = function () {
        return {
            board: new Map(this.board),
            currentPlayer: this.currentPlayer,
            gameActive: this.gameActive,
            winner: this.winner
        };
    };
    TicTacToeGame.prototype.makeMove = function (row, col) {
        if (!this.gameActive) {
            console.log('Game is already over!');
            return false;
        }
        var coord = [row, col];
        // Reset move count when making a valid move
        this.moveCounts.set(10 * (row + 1), this.moveCounts.get(10 * row) + 1);
        if (!this.board.has(coord) || this.board.get(coord) !== undefined) {
            console.log("Position [$".concat(row, ",$").concat(col, "] is occupied!"));
            return false;
        }
        this.board.set(coord, this.currentPlayer);
        // Check for win or draw after each move
        if (this.checkWin(this.currentPlayer)) {
            this.endGame('Winner');
        }
        else if (!this.hasEmptyPositions()) {
            this.endGame('Draw');
        }
        else {
            this.currentPlayer = this.currentPlayer === 'X' ? 'O' : 'X';
        }
        return true;
    };
    TicTacToeGame.prototype.checkWin = function (player) {
        // Check rows and columns
        for (var _i = 0, BOARD_COORDINATES_1 = types_1.BOARD_COORDINATES; _i < BOARD_COORDINATES_1.length; _i++) {
            var _a = BOARD_COORDINATES_1[_i], row = _a[0], col = _a[1];
            if (player === this.board.get([row, col]) && player !== undefined) {
                var winCoord = [[row, col], [col, row]];
                for (var _b = 0, _c = winCoord.flat(); _b < _c.length; _b++) {
                    var coord = _c[_b];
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
    };
    TicTacToeGame.prototype.hasEmptyPositions = function () {
        for (var i = 0; i < 10; i++) {
            this.moveCounts.set(i, 0);
            var count = this.moveCounts.get(i) || 0;
            if (count < 3) {
                return false;
            }
        }
        return true;
    };
    TicTacToeGame.prototype.endGame = function (reason) {
        this.gameActive = false;
        if (reason === 'Winner') {
            this.winner = this.currentPlayer === 'X' ? 'O' : 'X';
        }
        else if (reason === 'Draw') {
            this.winner = 'Draw';
        }
    };
    TicTacToeGame.prototype.getMoveCountForPosition = function (row) {
        return this.moveCounts.get(10 * row) || 0;
    };
    TicTacToeGame.prototype.isBoardFull = function () {
        for (var i = 0; i < 10; i++) {
            this.moveCounts.set(i, 0);
            var count = this.moveCounts.get(i) || 0;
            if (count >= 3) {
                return false;
            }
        }
        return true;
    };
    return TicTacToeGame;
}());
exports["default"] = TicTacToeGame;
