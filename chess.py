#!/usr/bin/env python3
"""
Chess Game in Terminal
A simple chess game that runs entirely in the terminal with stylized drawings.
"""

import os
import sys

class Piece:
    def __init__(self, color, symbol):
        self.color = color  # 'white' or 'black'
        self.symbol = symbol
        self.has_moved = False

    def get_valid_moves(self, board, start):
        moves = []
        for row in range(8):
            for col in range(8):
                if self.is_valid_move(board, start, (row, col)):
                    moves.append((row, col))
        return moves

class Pawn(Piece):
    def __init__(self, color):
        symbol = 'W-P' if color == 'white' else 'B-P'
        super().__init__(color, symbol)

    def is_valid_move(self, board, start, end):
        row_diff = end[0] - start[0]
        col_diff = abs(end[1] - start[1])
        direction = 1 if self.color == 'white' else -1

        if col_diff == 0:  # Forward move
            if not self.has_moved and row_diff == 2 * direction:
                # Check both squares are empty
                mid_row = start[0] + direction
                if board.grid[mid_row][start[1]] is None and board.grid[end[0]][end[1]] is None:
                    return True
            elif row_diff == direction and board.grid[end[0]][end[1]] is None:
                return True
        elif col_diff == 1 and row_diff == direction:  # Capture
            if board.grid[end[0]][end[1]] and board.grid[end[0]][end[1]].color != self.color:
                return True
        return False

class Rook(Piece):
    def __init__(self, color):
        symbol = 'W-R' if color == 'white' else 'B-R'
        super().__init__(color, symbol)

    def is_valid_move(self, board, start, end):
        if start[0] == end[0]:  # Same row
            step = 1 if end[1] > start[1] else -1
            for col in range(start[1] + step, end[1], step):
                if board.grid[start[0]][col]:
                    return False
            return board.grid[end[0]][end[1]] is None or board.grid[end[0]][end[1]].color != self.color
        elif start[1] == end[1]:  # Same column
            step = 1 if end[0] > start[0] else -1
            for row in range(start[0] + step, end[0], step):
                if board.grid[row][start[1]]:
                    return False
            return board.grid[end[0]][end[1]] is None or board.grid[end[0]][end[1]].color != self.color
        return False

class Knight(Piece):
    def __init__(self, color):
        symbol = 'W-N' if color == 'white' else 'B-N'
        super().__init__(color, symbol)

    def is_valid_move(self, board, start, end):
        row_diff = abs(end[0] - start[0])
        col_diff = abs(end[1] - start[1])
        if (row_diff == 2 and col_diff == 1) or (row_diff == 1 and col_diff == 2):
            target = board.grid[end[0]][end[1]]
            return target is None or target.color != self.color
        return False

class Bishop(Piece):
    def __init__(self, color):
        symbol = 'W-B' if color == 'white' else 'B-B'
        super().__init__(color, symbol)

    def is_valid_move(self, board, start, end):
        if abs(end[0] - start[0]) == abs(end[1] - start[1]):
            row_step = 1 if end[0] > start[0] else -1
            col_step = 1 if end[1] > start[1] else -1
            row, col = start[0] + row_step, start[1] + col_step
            while row != end[0]:
                if board.grid[row][col]:
                    return False
                row += row_step
                col += col_step
            return board.grid[end[0]][end[1]] is None or board.grid[end[0]][end[1]].color != self.color
        return False

class Queen(Piece):
    def __init__(self, color):
        symbol = 'W-Q' if color == 'white' else 'B-Q'
        super().__init__(color, symbol)

    def is_valid_move(self, board, start, end):
        # Queen moves like rook or bishop
        rook = Rook(self.color)
        bishop = Bishop(self.color)
        return rook.is_valid_move(board, start, end) or bishop.is_valid_move(board, start, end)

class King(Piece):
    def __init__(self, color):
        symbol = 'W-K' if color == 'white' else 'B-K'
        super().__init__(color, symbol)

    def is_valid_move(self, board, start, end):
        row_diff = abs(end[0] - start[0])
        col_diff = abs(end[1] - start[1])
        if row_diff <= 1 and col_diff <= 1 and (row_diff + col_diff) > 0:
            target = board.grid[end[0]][end[1]]
            return target is None or target.color != self.color
        return False

import random

class Board:
    def __init__(self, human_color='white'):
        self.grid = [[None for _ in range(8)] for _ in range(8)]
        self.human_color = human_color  # 'white' or 'black'
        self.setup_pieces()
        self.move_history = []
        self.valid_moves_highlight = []  # List of (row, col) to highlight

    def setup_pieces(self):
        # Place pieces on the board
        # White pieces
        self.grid[0][0] = Rook('white')
        self.grid[0][1] = Knight('white')
        self.grid[0][2] = Bishop('white')
        self.grid[0][3] = Queen('white')
        self.grid[0][4] = King('white')
        self.grid[0][5] = Bishop('white')
        self.grid[0][6] = Knight('white')
        self.grid[0][7] = Rook('white')
        for i in range(8):
            self.grid[1][i] = Pawn('white')

        # Black pieces
        self.grid[7][0] = Rook('black')
        self.grid[7][1] = Knight('black')
        self.grid[7][2] = Bishop('black')
        self.grid[7][3] = Queen('black')
        self.grid[7][4] = King('black')
        self.grid[7][5] = Bishop('black')
        self.grid[7][6] = Knight('black')
        self.grid[7][7] = Rook('black')
        for i in range(8):
            self.grid[6][i] = Pawn('black')

    def display(self):
        # Render the chess board with borders and separators
        # Adjust perspective based on human color
        if self.human_color == 'white':
            row_range = range(7, -1, -1)  # White at bottom
            row_labels = [str(i+1) for i in range(7, -1, -1)]
        else:
            row_range = range(0, 8)  # Black at bottom
            row_labels = [str(i+1) for i in range(0, 8)]

        board_str = "\n    ┌───┬───┬───┬───┬───┬───┬───┬───┐\n"
        for idx, row in enumerate(row_range):
            board_str += "   │"
            for col in range(8):
                if (row, col) in self.valid_moves_highlight:
                    cell = "\033[32m O \033[0m"  # Green O
                else:
                    piece = self.grid[row][col]
                    if piece:
                        cell = f"{piece.symbol:>3}"
                    else:
                        cell = " . " if (row + col) % 2 == 0 else "   "
                board_str += f"{cell}│"
            board_str += f" {row_labels[idx]}\n"
            if idx < 7:
                board_str += "   ├───┼───┼───┼───┼───┼───┼───┼───┤\n"
        board_str += "    └───┴───┴───┴───┴───┴───┴───┴───┘\n"
        board_str += "     a   b   c   d   e   f   g   h\n"

        # History
        history_str = "Move History:\n"
        for i, move in enumerate(self.move_history[-10:]):  # Last 10 moves
            history_str += f"{i+1}. {move}\n"

        # Combine board and history
        lines_board = board_str.split('\n')
        lines_history = history_str.split('\n')

        max_lines = max(len(lines_board), len(lines_history))
        combined = []
        for i in range(max_lines):
            board_line = lines_board[i] if i < len(lines_board) else ""
            history_line = lines_history[i] if i < len(lines_history) else ""
            combined.append(f"{board_line:<50} {history_line}")

        print('\n'.join(combined))

    def make_move(self, start, end):
        # Move piece from start to end
        piece = self.grid[start[0]][start[1]]
        if piece and piece.is_valid_move(self, start, end):
            self.grid[end[0]][end[1]] = piece
            self.grid[start[0]][start[1]] = None
            piece.has_moved = True
            move_str = f"{piece.symbol} {chr(97+start[1])}{start[0]+1} to {chr(97+end[1])}{end[0]+1}"
            self.move_history.append(move_str)
            return True
        return False

    def get_all_valid_moves(self, color):
        moves = []
        for row in range(8):
            for col in range(8):
                piece = self.grid[row][col]
                if piece and piece.color == color:
                    for end_row in range(8):
                        for end_col in range(8):
                            if piece.is_valid_move(self, (row, col), (end_row, end_col)):
                                moves.append(((row, col), (end_row, end_col)))
        return moves

    def ai_move(self, color):
        valid_moves = self.get_all_valid_moves(color)
        if valid_moves:
            move = random.choice(valid_moves)
            self.make_move(move[0], move[1])
            return True
        return False

def main():
    print("Welcome to Chess Game!")
    print("Select game mode:")
    print("1. Pro Mode")
    print("2. Noob Mode")
    while True:
        try:
            mode_choice = int(input("Enter mode (1 or 2): ").strip())
            if mode_choice == 1:
                game_mode = 'pro'
                break
            elif mode_choice == 2:
                game_mode = 'noob'
                break
            else:
                print("Invalid choice. Please enter 1 or 2.")
        except ValueError:
            print("Invalid input. Please enter 1 or 2.")

    # Sortear cor do jogador humano
    human_color = random.choice(['white', 'black'])
    print(f"You are playing as {human_color}!")
    board = Board(human_color)
    current_player = 'white'

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')  # Clear screen
        board.display()

        if current_player == human_color:
            print(f"\nYour turn ({human_color}).")
            try:
                start_input = input("Enter start position (e.g., e2): ").strip().lower()
                if start_input == 'quit':
                    break

                # Parse start
                start_col = ord(start_input[0]) - ord('a')
                start_row = int(start_input[1]) - 1
                start = (start_row, start_col)

                piece = board.grid[start_row][start_col]
                if not piece or piece.color != current_player:
                    print("No valid piece at that position. Try again.")
                    input("Press Enter to continue...")
                    continue

                if game_mode == 'noob':
                    print(f"Selected piece: {piece.symbol}")
                    confirm = input("Confirm this piece? (y/n): ").strip().lower()
                    if confirm != 'y':
                        continue

                    # Get valid moves and highlight
                    board.valid_moves_highlight = piece.get_valid_moves(board, start)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    board.display()
                    print(f"\nValid moves for {piece.symbol} are highlighted in green.")

                end_input = input("Enter end position (e.g., e4): ").strip().lower()

                # Parse end
                end_col = ord(end_input[0]) - ord('a')
                end_row = int(end_input[1]) - 1
                end = (end_row, end_col)

                # Check if move is valid
                if board.make_move(start, end):
                    board.valid_moves_highlight = []  # Clear highlights
                    current_player = 'black' if current_player == 'white' else 'white'
                else:
                    print("Invalid move. Try again.")
                    board.valid_moves_highlight = []  # Clear highlights
                    input("Press Enter to continue...")

            except (ValueError, IndexError):
                print("Invalid input. Try again.")
                board.valid_moves_highlight = []  # Clear highlights
                input("Press Enter to continue...")
        else:
            print(f"\nComputer's turn ({current_player}).")
            input("Press Enter for computer to move...")
            if board.ai_move(current_player):
                current_player = 'black' if current_player == 'white' else 'white'
            else:
                print("Computer has no valid moves. Game over.")
                break

    # Save history option
    save = input("Save game history? (y/n): ").strip().lower()
    if save == 'y':
        with open('chess_history.txt', 'w') as f:
            f.write('\n'.join(board.move_history))
        print("History saved to chess_history.txt")

if __name__ == "__main__":
    main()
