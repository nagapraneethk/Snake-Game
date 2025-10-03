# Snake Game

A classic Snake game implementation using Python's Turtle graphics library. Control a snake to eat food and grow longer while avoiding walls and your own tail!

## Features

- **Classic Snake Gameplay**: Guide your snake to eat blue food pellets and grow longer
- **Score Tracking**: Keep track of your current score as you eat more food
- **Collision Detection**: Game ends when you hit the walls or your own body
- **Smooth Controls**: Use WASD or arrow keys for movement
- **Retro Graphics**: Black background with white snake and blue food

## How to Play

1. Use the following keys to control your snake:
   - `W` or `↑` - Move Up
   - `A` or `←` - Move Left
   - `S` or `↓` - Move Down
   - `D` or `→` - Move Right

2. Eat the blue food circles to grow your snake and increase your score
3. Avoid hitting the walls or your own snake body
4. Try to get the highest score possible!

## Game Rules

- The snake moves continuously in the direction it's facing
- Eating food makes the snake grow longer and increases your score
- The game ends if:
  - The snake hits any of the four walls
  - The snake's head touches any part of its body
- No reversing direction directly (can't go backwards into yourself)

## Project Structure

- `main.py` - Main game loop and setup
- `snake.py` - Snake class handling movement and growth
- `Food.py` - Food class managing food placement
- `Score.py` - Score display and game over handling

## Requirements

- Python 3.x
- Turtle graphics library (built-in with Python)

## How to Run

1. Navigate to the Snake Game directory
2. Run the main game file:
   ```bash
   python main.py
   ```

## Controls

| Key | Action |
|-----|--------|
| W / ↑ | Move Up |
| A / ← | Move Left |
| S / ↓ | Move Down |
| D / → | Move Right |

## Game Mechanics

- **Snake Movement**: The snake moves at a constant speed in the current direction
- **Food Consumption**: When the snake's head touches food (within 15 units), the food moves to a new random location
- **Growth**: Each food eaten adds a new segment to the snake
- **Collision**: Game checks for wall collisions and self-collision each frame

## Technical Details

- **Screen Size**: 600x600 pixels
- **Snake Speed**: Moves 20 units per frame
- **Frame Rate**: ~12.5 FPS (0.08 second delay between updates)
- **Food Detection**: Distance-based collision (≤15 units)
- **Boundary**: -280 to +280 on X-axis, -280 to +269 on Y-axis

Enjoy playing the classic Snake game!