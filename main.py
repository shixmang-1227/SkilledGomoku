import os
import sys
import pygame

# Suppress Pygame welcome message
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
# Disable ALSA audio driver to avoid errors on some systems
os.environ['SDL_AUDIODRIVER'] = 'dummy'

from game.board import Board
from game.constants import (
    WIDTH, HEIGHT, SQUARE_SIZE, BLACK, WHITE, BLACK_COLOR, WHITE_COLOR,
    LIBASHANXI_COOLDOWN, ROWS
)
from ui.game_ui import GameUI

def main():
    try:
        pygame.init()
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Gomoku')
        
        board = Board()
        game_ui = GameUI(screen, board)
        
        # Game loop
        running = True
        current_player = BLACK  # Black goes first
        turn_count = 0
        
        # Initialize libashanxi button
        game_ui.libashanxi_button.cooldown = 0
        game_ui.libashanxi_button.is_enabled = True
        
        while running:
            mouse_click = False
            mouse_pos = pygame.mouse.get_pos()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_click = True
                    pos = pygame.mouse.get_pos()
                    
                    # Check if a button was clicked
                    button_action = game_ui.check_button_clicks(pos, mouse_click, current_player)
                    
                    if button_action == "feishazoushi":
                        # Remove a random opponent piece
                        if board.remove_random_opponent_piece(current_player):
                            # Disable the button after use (until next turn)
                            game_ui.feishazoushi_button.is_enabled = False
                    
                    elif button_action == "libashanxi" and game_ui.libashanxi_button.is_enabled:
                        # Clear the board
                        board.clear_board()
                        # Set cooldown
                        game_ui.libashanxi_button.is_enabled = False
                        game_ui.libashanxi_button.cooldown = LIBASHANXI_COOLDOWN
                    
                    # Check if a stone was placed
                    elif pos[1] < ROWS * SQUARE_SIZE:  # Only if click is on the board
                        col = pos[0] // SQUARE_SIZE
                        row = pos[1] // SQUARE_SIZE
                        
                        if board.is_valid_move(row, col):
                            board.place_stone(row, col, current_player)
                            turn_count += 1
                            
                            # Re-enable feishazoushi button for next player
                            game_ui.feishazoushi_button.is_enabled = True
                            
                            # Update libashanxi cooldown if it's active
                            if game_ui.libashanxi_button.cooldown > 0:
                                game_ui.libashanxi_button.cooldown -= 1
                                if game_ui.libashanxi_button.cooldown == 0:
                                    game_ui.libashanxi_button.is_enabled = True
                            
                            if board.check_win(row, col, current_player):
                                winner = "Black" if current_player == BLACK else "White"
                                # Show a popup window with the winner information
                                game_ui.show_winner_popup(winner)
                                # Reset the game
                                board.reset()
                                turn_count = 0
                                # Reset button states
                                game_ui.feishazoushi_button.is_enabled = True
                                game_ui.libashanxi_button.is_enabled = False
                                game_ui.libashanxi_button.cooldown = LIBASHANXI_COOLDOWN
                            else:
                                # Switch player
                                current_player = WHITE if current_player == BLACK else BLACK
            
            # Update the display
            game_ui.draw(current_player, turn_count)
            pygame.display.update()
            
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()