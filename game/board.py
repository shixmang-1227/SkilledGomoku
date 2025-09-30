import numpy as np
import random
from game.constants import ROWS, COLS, WIN_COUNT, BLACK, WHITE

class Board:
    def __init__(self):
        self.board = np.zeros((ROWS, COLS), dtype=int)
        self.last_move = None
    
    def reset(self):
        """Reset the board to initial state"""
        self.board = np.zeros((ROWS, COLS), dtype=int)
        self.last_move = None
        
    def remove_random_opponent_piece(self, current_player):
        """Remove a random opponent piece from the board
        
        Args:
            current_player: The current player (BLACK or WHITE)
            
        Returns:
            bool: True if a piece was removed, False if no opponent pieces found
        """
        opponent = WHITE if current_player == BLACK else BLACK
        opponent_positions = []
        
        # Find all opponent pieces
        for row in range(ROWS):
            for col in range(COLS):
                if self.board[row, col] == opponent:
                    opponent_positions.append((row, col))
        
        # If no opponent pieces, return False
        if not opponent_positions:
            return False
        
        # Select a random opponent piece and remove it
        row, col = random.choice(opponent_positions)
        self.board[row, col] = 0
        return True
    
    def clear_board(self):
        """Remove all pieces from the board but keep the game state
        
        Returns:
            int: The number of pieces removed
        """
        piece_count = np.count_nonzero(self.board)
        self.board = np.zeros((ROWS, COLS), dtype=int)
        self.last_move = None
        return piece_count
    
    def is_valid_move(self, row, col):
        """Check if a move is valid"""
        if row < 0 or row >= ROWS or col < 0 or col >= COLS:
            return False
        return self.board[row, col] == 0
    
    def place_stone(self, row, col, player):
        """Place a stone on the board"""
        if self.is_valid_move(row, col):
            self.board[row, col] = player
            self.last_move = (row, col)
            return True
        return False
    
    def check_win(self, row, col, player):
        """Check if the last move resulted in a win"""
        # Define the directions to check: horizontal, vertical, diagonal, anti-diagonal
        directions = [
            [(0, 1), (0, -1)],  # Horizontal
            [(1, 0), (-1, 0)],  # Vertical
            [(1, 1), (-1, -1)], # Diagonal
            [(1, -1), (-1, 1)]  # Anti-diagonal
        ]
        
        for dir_pair in directions:
            count = 1  # Count the stone just placed
            
            # Check in both directions
            for dr, dc in dir_pair:
                r, c = row, col
                
                # Count consecutive stones in this direction
                for _ in range(WIN_COUNT - 1):
                    r += dr
                    c += dc
                    
                    if (r < 0 or r >= ROWS or c < 0 or c >= COLS or 
                        self.board[r, c] != player):
                        break
                    
                    count += 1
            
            # If we found enough consecutive stones, it's a win
            if count >= WIN_COUNT:
                return True
        
        return False
    
    def get_board_state(self):
        """Return the current board state"""
        return self.board.copy()