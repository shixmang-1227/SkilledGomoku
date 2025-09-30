import unittest
import numpy as np
from game.board import Board
from game.constants import BLACK, WHITE

class TestGomokuGame(unittest.TestCase):
    def setUp(self):
        self.board = Board()
    
    def test_board_initialization(self):
        """Test that the board initializes correctly"""
        board_state = self.board.get_board_state()
        self.assertEqual(board_state.shape, (19, 19))
        self.assertTrue(np.all(board_state == 0))
    
    def test_valid_move(self):
        """Test valid move detection"""
        # Valid move
        self.assertTrue(self.board.is_valid_move(7, 7))
        
        # Place a stone and check that the position is no longer valid
        self.board.place_stone(7, 7, BLACK)
        self.assertFalse(self.board.is_valid_move(7, 7))
        
        # Out of bounds moves
        self.assertFalse(self.board.is_valid_move(-1, 7))
        self.assertFalse(self.board.is_valid_move(7, -1))
        self.assertFalse(self.board.is_valid_move(19, 7))
        self.assertFalse(self.board.is_valid_move(7, 19))
    
    def test_place_stone(self):
        """Test stone placement"""
        self.board.place_stone(7, 7, BLACK)
        board_state = self.board.get_board_state()
        self.assertEqual(board_state[7, 7], BLACK)
        
        self.board.place_stone(8, 8, WHITE)
        board_state = self.board.get_board_state()
        self.assertEqual(board_state[8, 8], WHITE)
    
    def test_win_detection_horizontal(self):
        """Test win detection for horizontal line"""
        # Place 5 black stones in a horizontal row
        for col in range(5):
            self.board.place_stone(7, col, BLACK)
            
        # Check win condition after the last stone
        self.assertTrue(self.board.check_win(7, 4, BLACK))
        
        # Reset and place only 4 stones (not a win)
        self.board.reset()
        for col in range(4):
            self.board.place_stone(7, col, BLACK)
            
        self.assertFalse(self.board.check_win(7, 3, BLACK))
    
    def test_win_detection_vertical(self):
        """Test win detection for vertical line"""
        # Place 5 white stones in a vertical column
        for row in range(5):
            self.board.place_stone(row, 7, WHITE)
            
        # Check win condition after the last stone
        self.assertTrue(self.board.check_win(4, 7, WHITE))
    
    def test_win_detection_diagonal(self):
        """Test win detection for diagonal line"""
        # Place 5 black stones in a diagonal
        for i in range(5):
            self.board.place_stone(i, i, BLACK)
            
        # Check win condition after the last stone
        self.assertTrue(self.board.check_win(4, 4, BLACK))
    
    def test_win_detection_anti_diagonal(self):
        """Test win detection for anti-diagonal line"""
        # Place 5 white stones in an anti-diagonal
        for i in range(5):
            self.board.place_stone(i, 4-i, WHITE)
            
        # Check win condition after the last stone
        self.assertTrue(self.board.check_win(4, 0, WHITE))
    
    def test_reset(self):
        """Test board reset functionality"""
        # Place some stones
        self.board.place_stone(7, 7, BLACK)
        self.board.place_stone(8, 8, WHITE)
        
        # Reset the board
        self.board.reset()
        
        # Check that the board is empty
        board_state = self.board.get_board_state()
        self.assertTrue(np.all(board_state == 0))

if __name__ == "__main__":
    unittest.main()