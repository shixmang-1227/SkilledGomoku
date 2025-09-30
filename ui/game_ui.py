import sys
import pygame
from game.constants import (
    ROWS, COLS, SQUARE_SIZE, BLACK, WHITE, BLACK_COLOR, WHITE_COLOR,
    BOARD_COLOR, LINE_COLOR, BUTTON_COLOR, BUTTON_HOVER_COLOR,
    BUTTON_DISABLED_COLOR, BUTTON_HEIGHT, BUTTON_WIDTH, BUTTON_MARGIN,
    HEIGHT, WIDTH, LIBASHANXI_COOLDOWN
)

class Button:
    def __init__(self, x, y, width, height, text, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.is_hovered = False
        self.is_enabled = True
        self.cooldown = 0
    
    def draw(self, screen):
        # Choose color based on state
        if not self.is_enabled:
            color = BUTTON_DISABLED_COLOR
        elif self.is_hovered:
            color = BUTTON_HOVER_COLOR
        else:
            color = BUTTON_COLOR
            
        # Draw button rectangle
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, BLACK_COLOR, self.rect, 2)  # Border
        
        # Draw text
        text_surf = self.font.render(self.text, True, WHITE_COLOR)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
        
        # Draw cooldown if applicable
        if self.cooldown > 0:
            cooldown_text = self.font.render(f"({self.cooldown})", True, WHITE_COLOR)
            cooldown_rect = cooldown_text.get_rect(
                center=(self.rect.centerx, self.rect.centery + 20)
            )
            screen.blit(cooldown_text, cooldown_rect)
    
    def update(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        
    def is_clicked(self, mouse_pos, mouse_click):
        return self.is_enabled and self.rect.collidepoint(mouse_pos) and mouse_click

class GameUI:
    def __init__(self, screen, board):
        self.screen = screen
        self.board = board
        self.font = pygame.font.SysFont('Arial', 24)
        self.button_font = pygame.font.SysFont('Arial', 16)
        
        # Create buttons
        button_y = HEIGHT - BUTTON_HEIGHT - BUTTON_MARGIN
        
        # Feishazoushi button (left)
        self.feishazoushi_button = Button(
            BUTTON_MARGIN,
            button_y,
            BUTTON_WIDTH,
            BUTTON_HEIGHT,
            "feishazoushi",
            self.button_font
        )
        
        # Add description text for feishazoushi
        self.feishazoushi_desc = "Use before placing your piece"
        
        # Libashanxi button (right)
        self.libashanxi_button = Button(
            WIDTH - BUTTON_WIDTH - BUTTON_MARGIN,
            button_y,
            BUTTON_WIDTH,
            BUTTON_HEIGHT,
            "libashanxi",
            self.button_font
        )
    
    def draw_board(self):
        """Draw the game board"""
        # Fill the background with board color
        self.screen.fill(BOARD_COLOR)
        
        # Draw the grid lines
        for row in range(ROWS):
            pygame.draw.line(
                self.screen, 
                LINE_COLOR, 
                (0, row * SQUARE_SIZE), 
                (COLS * SQUARE_SIZE, row * SQUARE_SIZE)
            )
        
        for col in range(COLS):
            pygame.draw.line(
                self.screen, 
                LINE_COLOR, 
                (col * SQUARE_SIZE, 0), 
                (col * SQUARE_SIZE, ROWS * SQUARE_SIZE)
            )
        
        # Draw the center point and the four "star points"
        center = (ROWS // 2, COLS // 2)
        # Standard star points for 19x19 board (3-3, 3-9, 3-15, 9-3, 9-15, 15-3, 15-9, 15-15)
        star_points = [
            (3, 3), (3, 9), (3, 15),
            (9, 3), (9, 15),
            (15, 3), (15, 9), (15, 15)
        ]
        
        # Add center to star points
        star_points.append(center)
        
        # Draw all star points
        for row, col in star_points:
            pygame.draw.circle(
                self.screen,
                BLACK_COLOR,
                (col * SQUARE_SIZE, row * SQUARE_SIZE),
                5
            )
    
    def draw_stones(self):
        """Draw the stones on the board"""
        board_state = self.board.get_board_state()
        
        for row in range(ROWS):
            for col in range(COLS):
                if board_state[row, col] != 0:
                    color = BLACK_COLOR if board_state[row, col] == BLACK else WHITE_COLOR
                    
                    # Draw the stone
                    pygame.draw.circle(
                        self.screen,
                        color,
                        (col * SQUARE_SIZE + SQUARE_SIZE // 2, 
                         row * SQUARE_SIZE + SQUARE_SIZE // 2),
                        SQUARE_SIZE // 2 - 2
                    )
                    
                    # Draw a border for white stones to make them more visible
                    if color == WHITE_COLOR:
                        pygame.draw.circle(
                            self.screen,
                            BLACK_COLOR,
                            (col * SQUARE_SIZE + SQUARE_SIZE // 2, 
                             row * SQUARE_SIZE + SQUARE_SIZE // 2),
                            SQUARE_SIZE // 2 - 2,
                            1
                        )
    
    def draw_status(self, current_player):
        """Draw the current game status"""
        player_text = "Black's Turn" if current_player == BLACK else "White's Turn"
        text_surface = self.font.render(player_text, True, BLACK_COLOR)
        self.screen.blit(text_surface, (10, ROWS * SQUARE_SIZE + 10))
    
    def draw_buttons(self, mouse_pos):
        """Draw the special ability buttons"""
        # Update button hover states
        self.feishazoushi_button.update(mouse_pos)
        self.libashanxi_button.update(mouse_pos)
        
        # Draw buttons
        self.feishazoushi_button.draw(self.screen)
        self.libashanxi_button.draw(self.screen)
        
        # Draw feishazoushi description
        desc_font = pygame.font.SysFont('Arial', 12)
        desc_text = desc_font.render(self.feishazoushi_desc, True, BLACK_COLOR)
        desc_rect = desc_text.get_rect(
            center=(
                self.feishazoushi_button.rect.centerx,
                self.feishazoushi_button.rect.bottom + 10
            )
        )
        self.screen.blit(desc_text, desc_rect)
    
    def check_button_clicks(self, mouse_pos, mouse_click, current_player):
        """Check if any buttons were clicked
        
        Args:
            mouse_pos: Current mouse position
            mouse_click: Whether mouse was clicked
            current_player: Current player (BLACK or WHITE)
            
        Returns:
            str or None: The action to perform, or None if no button was clicked
        """
        if self.feishazoushi_button.is_clicked(mouse_pos, mouse_click):
            return "feishazoushi"
        
        if self.libashanxi_button.is_clicked(mouse_pos, mouse_click):
            return "libashanxi"
            
        return None
    
    def update_button_states(self, turn_count):
        """Update button states based on game state
        
        Args:
            turn_count: Current turn count
        """
        # The cooldown is now handled in main.py when a piece is placed
        # This method now only ensures the button state is consistent
        if self.libashanxi_button.cooldown == 0:
            self.libashanxi_button.is_enabled = True
    
    def draw(self, current_player=None, turn_count=0):
        """Draw the complete game UI"""
        self.draw_board()
        self.draw_stones()
        
        # Get current mouse position for button hover effects
        mouse_pos = pygame.mouse.get_pos()
        
        if current_player is not None:
            self.draw_status(current_player)
            self.update_button_states(turn_count)
            self.draw_buttons(mouse_pos)
            
    def show_winner_popup(self, winner):
        """Show a popup window with the winner information"""
        # Create a popup surface
        popup_width, popup_height = 300, 150
        popup_surface = pygame.Surface((popup_width, popup_height))
        popup_surface.fill((245, 245, 245))  # Light gray background
        
        # Add a border
        pygame.draw.rect(popup_surface, (0, 0, 0), (0, 0, popup_width, popup_height), 2)
        
        # Create the title text
        title_font = pygame.font.SysFont('Arial', 28, bold=True)
        title_text = title_font.render("Game Over", True, (0, 0, 0))
        title_rect = title_text.get_rect(center=(popup_width // 2, 40))
        popup_surface.blit(title_text, title_rect)
        
        # Create the winner text
        winner_font = pygame.font.SysFont('Arial', 24)
        winner_text = winner_font.render(f"{winner} wins!", True, (0, 0, 0))
        winner_rect = winner_text.get_rect(center=(popup_width // 2, 80))
        popup_surface.blit(winner_text, winner_rect)
        
        # Create the continue text
        continue_font = pygame.font.SysFont('Arial', 18)
        continue_text = continue_font.render("Click anywhere to continue", True, (100, 100, 100))
        continue_rect = continue_text.get_rect(center=(popup_width // 2, 120))
        popup_surface.blit(continue_text, continue_rect)
        
        # Position the popup in the center of the screen
        screen_width, screen_height = self.screen.get_size()
        popup_x = (screen_width - popup_width) // 2
        popup_y = (screen_height - popup_height) // 2
        
        # Draw the popup on the screen
        self.screen.blit(popup_surface, (popup_x, popup_y))
        pygame.display.update()
        
        # Wait for a click to continue
        waiting_for_click = True
        while waiting_for_click:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    waiting_for_click = False