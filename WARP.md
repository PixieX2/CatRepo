# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Development commands

### Install dependencies

This project depends on Pygame and Python 3.9+.

In a virtual environment or your global Python environment, install Pygame:

```bash path=null start=null
pip install pygame
```

### Run the game

From the repository root (where `main.py` lives), run:

```bash path=null start=null
python main.py
```

This starts the Pygame window and runs the Snake game. Use arrow keys or WASD to control the snake.

### Linting and tests

There is currently no linting or test configuration checked into the repository, and no `tests/` directory. If you add these, prefer to keep test entry points and scripts at the repository root so future agents can easily discover them.

## Code architecture and structure

### Entry point

- `main.py` is the executable entry point.
  - It imports `run_game` from `snake_game.game` and calls it under the `if __name__ == "__main__":` guard.
  - There is no CLI argument parsing or configuration; all behavior is driven from the Pygame event loop inside `run_game`.

### Package layout

- `snake_game/` is a simple Python package containing the game implementation.
  - `snake_game/__init__.py` is currently empty and exists primarily to define the package so `snake_game.game` can be imported.
  - `snake_game/game.py` contains all gameplay logic and rendering; there are no additional modules splitting concerns.

### Game state and core loop (`snake_game/game.py`)

- **Constants and configuration**
  - Grid and screen dimensions are defined via `CELL_SIZE`, `GRID_WIDTH`, `GRID_HEIGHT`, and derived `SCREEN_WIDTH`, `SCREEN_HEIGHT`.
  - Colors (black, white, green, red) and direction vectors (`UP`, `DOWN`, `LEFT`, `RIGHT`) are defined as module-level constants.
  - `Position` is a type alias (`Tuple[int, int]`) representing grid coordinates.

- **Utility functions**
  - `random_empty_cell(snake)` encapsulates food spawning logic:
    - Randomly samples grid coordinates until it finds one not currently occupied by the snake body.
  - `draw_block(surface, color, pos)` is a small rendering helper that converts grid coordinates into pixel-space rectangles and draws them using `pygame.draw.rect`.

- **Main game loop (`run_game`)**
  - Initializes Pygame, creates the main window (`screen`), a `Clock`, and a font for rendering text.
  - Initializes game state:
    - The snake is represented as a `List[Position]` and starts as three segments centered in the grid, facing right.
    - `direction` is one of the direction vectors; `food` is a random unoccupied cell from `random_empty_cell`; `score` starts at 0.
  - The main loop (`while running:`) handles:
    - **Input and direction changes**: Reads Pygame events, mapping arrow keys and WASD to direction vectors while preventing 180° reversals.
    - **Movement and collisions**:
      - Computes a new head position from current head + `direction`.
      - Ends the game if the new head is outside the grid (wall collision) or intersects the body (self-collision).
      - Inserts the new head at the start of the snake list and either grows (if on food) or pops the tail segment.
    - **Food and scoring**:
      - When the head reaches `food`, increments `score` and respawns food via `random_empty_cell`.
    - **Rendering**:
      - Clears the screen, draws food and each snake segment as colored rectangles, and then blits a `Score: N` label before flipping the display.
    - The loop is frame-rate limited via `clock.tick(10)` to control game speed.
  - **Game-over handling**:
    - After the main loop exits, the screen is cleared and a simple game-over screen is drawn with final score.
    - A secondary loop waits for either a key press or window close event before calling `pygame.quit()`.

### Design characteristics

- The game logic is intentionally minimal and contained entirely within a single module (`snake_game/game.py`).
- All state (snake body, direction, food position, score) is kept as local variables inside `run_game`; there are no classes or global mutable state.
- The coordinate system is grid-based, with rendering handled by translating grid positions to pixel rectangles using the shared `CELL_SIZE` constant.
- Input, physics (movement and collision checks), and rendering are all performed in a single main loop, making the flow easy to follow for small modifications (e.g., changing grid size, speed, or adding new rules).
