# Gomoku Game

A simple implementation of the Gomoku (Five in a Row) game using Python and Pygame.

## Game Rules

Gomoku is a two-player board game played on a 15×15 grid. Players alternate placing black and white stones on the board, with the goal of getting five stones in a row (horizontally, vertically, or diagonally).

- Black plays first
- The first player to form an unbroken chain of five stones wins
- If the board fills up without a winner, the game is a draw

## Requirements

- Python 3.7+
- Pygame
- NumPy

## Installation

1. Clone this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## How to Play

Run the game with:
```
python main.py
```

- Click on the board to place a stone
- Black goes first, then players alternate
- The game will announce the winner and restart after a short delay

### Troubleshooting

If you see ALSA errors when running the game on Linux, don't worry - these are related to the audio system and don't affect the game's functionality since we're not using audio features. The game has been configured to use a dummy audio driver to suppress these errors.

If you still encounter issues, you can manually set these environment variables before running the game:

```
export PYGAME_HIDE_SUPPORT_PROMPT=hide
export SDL_AUDIODRIVER=dummy
python main.py
```

## Project Structure

- `main.py`: Entry point for the game
- `game/`: Contains game logic
  - `board.py`: Board representation and game rules
  - `constants.py`: Game constants and settings
- `ui/`: Contains UI components
  - `game_ui.py`: Rendering and display logic