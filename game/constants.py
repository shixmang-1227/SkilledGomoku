# Board dimensions
ROWS, COLS = 19, 19  # Standard Gomoku board size
SQUARE_SIZE = 35  # Slightly smaller squares to fit the larger board
WIDTH = COLS * SQUARE_SIZE
HEIGHT = ROWS * SQUARE_SIZE + 60  # Added extra height for buttons
BOARD_COLOR = (222, 184, 135)  # Light brown/tan color for the board
LINE_COLOR = (0, 0, 0)  # Black lines

# Colors
BLACK_COLOR = (0, 0, 0)
WHITE_COLOR = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
BUTTON_COLOR = (70, 130, 180)  # Steel blue
BUTTON_HOVER_COLOR = (100, 149, 237)  # Cornflower blue
BUTTON_DISABLED_COLOR = (169, 169, 169)  # Dark gray

# Player values for the board (integers)
BLACK = 1
WHITE = 2

# Game settings
WIN_COUNT = 5  # Number of stones in a row to win

# Button settings
BUTTON_HEIGHT = 40
BUTTON_WIDTH = 150
BUTTON_MARGIN = 20
LIBASHANXI_COOLDOWN = 20  # Number of turns before libashanxi can be used again