import pygame
import sys
import random

# Initialize
pygame.init()
WIDTH, HEIGHT = 900, 600
CELL = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("Snake Game")

# Snake and direction
snake = [(100, 100), (80, 100), (60, 100)]
direction = (CELL, 0)

# Function to place food safely
def place_food():
    empty_cells = [(x, y) for x in range(0, WIDTH, CELL)
                   for y in range(0, HEIGHT, CELL) if (x, y) not in snake]
    return random.choice(empty_cells) if empty_cells else None

food = place_food()

# Function to draw the game
def draw():
    screen.fill((0, 0, 0))
    for s in snake:
        pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(*s, CELL, CELL))
    if food:
        pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(*food, CELL, CELL))
    pygame.display.flip()

# Function to show game over message
def show_game_over(message="Game Over"):
    font = pygame.font.SysFont(None, 48)
    text = font.render(message, True, (255, 255, 255))
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text, rect)
    pygame.display.flip()
    pygame.time.wait(2000)

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, CELL):
                direction = (0, -CELL)
            elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                direction = (0, CELL)
            elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                direction = (-CELL, 0)
            elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                direction = (CELL, 0)

    # Move the snake
    new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

    # Check collisions
    if (new_head in snake or
        not 0 <= new_head[0] < WIDTH or
        not 0 <= new_head[1] < HEIGHT):
        show_game_over("Game Over")
        pygame.quit()
        sys.exit()

    snake.insert(0, new_head)

    if new_head == food:
        food = place_food()
        if food is None:
            show_game_over("You Win!")
            pygame.quit()
            sys.exit()
    else:
        snake.pop()

    draw()
    clock.tick(10)




