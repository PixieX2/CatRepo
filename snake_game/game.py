import pygame
import random
from typing import List, Tuple

# Grid settings
CELL_SIZE = 20
GRID_WIDTH = 30  # 30 * 20 = 600 px
GRID_HEIGHT = 20  # 20 * 20 = 400 px

# Screen settings
SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

Position = Tuple[int, int]


def random_empty_cell(snake: List[Position]) -> Position:
    """Return a random cell that is not occupied by the snake."""
    while True:
        pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if pos not in snake:
            return pos


def draw_block(surface: pygame.Surface, color, pos: Position) -> None:
    x, y = pos
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(surface, color, rect)


def run_game() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 24)

    # Initial snake: 3 segments in the middle
    snake: List[Position] = [
        (GRID_WIDTH // 2 + i, GRID_HEIGHT // 2) for i in range(0, -3, -1)
    ]
    direction = RIGHT
    food = random_empty_cell(snake)
    score = 0

    running = True
    while running:
        clock.tick(10)  # 10 FPS -> game speed

        # Input handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_UP, pygame.K_w) and direction != DOWN:
                    direction = UP
                elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != UP:
                    direction = DOWN
                elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != RIGHT:
                    direction = LEFT
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != LEFT:
                    direction = RIGHT

        # Move snake
        head_x, head_y = snake[0]
        dx, dy = direction
        new_head = (head_x + dx, head_y + dy)

        # Check collisions with walls
        if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
            running = False

        # Check collisions with self
        if new_head in snake:
            running = False

        snake.insert(0, new_head)

        # Check if food eaten
        if new_head == food:
            score += 1
            food = random_empty_cell(snake)
        else:
            snake.pop()  # remove tail

        # Drawing
        screen.fill(BLACK)

        # Draw food
        draw_block(screen, RED, food)

        # Draw snake
        for segment in snake:
            draw_block(screen, GREEN, segment)

        # Draw score
        score_surf = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_surf, (5, 5))

        pygame.display.flip()

    # Simple game over screen
    screen.fill(BLACK)
    game_over_text = font.render("Game Over - press any key or close window", True, WHITE)
    score_text = font.render(f"Final Score: {score}", True, WHITE)
    screen.blit(game_over_text, (20, SCREEN_HEIGHT // 2 - 20))
    screen.blit(score_text, (20, SCREEN_HEIGHT // 2 + 10))
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                waiting = False

    pygame.quit()
