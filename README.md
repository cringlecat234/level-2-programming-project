# Python Platformer Game

A simple 2D platformer game built with Python and Pygame.

## Features

- Player movement with arrow keys
- Jumping with spacebar
- Gravity and collision detection
- Camera system that follows the player
- Multiple platforms to explore
- Simple level design

## Installation

1. Make sure you have Python 3.x installed
2. Install Pygame:
   ```
   pip install pygame
   ```

## How to Play

1. Run the game:
   ```
   python platformer.py
   ```

2. Controls:
   - **Left/Right Arrow Keys**: Move left/right
   - **Spacebar**: Jump
   - **Close Window**: Exit the game

## Game Mechanics

- The player (blue square) can move left and right
- Press space to jump (only works when on the ground)
- Brown blocks are platforms you can stand on
- The camera follows the player as they move right
- Explore the level by moving right to find more platforms

## Files

- `platformer.py` - Main game file
- `gmae.py` - Empty file (can be removed)

## Customization

You can easily modify the game by editing these values in `platformer.py`:

- `SCREEN_WIDTH`, `SCREEN_HEIGHT` - Game window size
- `GRAVITY` - How strong gravity is
- `JUMP_STRENGTH` - How high the player jumps
- `PLAYER_SPEED` - How fast the player moves
- Add more platforms in the `create_level()` method

Enjoy the game!
