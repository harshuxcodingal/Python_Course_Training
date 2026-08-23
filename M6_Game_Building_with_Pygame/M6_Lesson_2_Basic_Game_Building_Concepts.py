"""
M6 Lesson 2 - Basic Game Building Concepts

Topics:
- Game loop
- Coordinates
- Moving objects
- Keyboard input
- Frame rate
- Basic collision detection
"""

import pygame

pygame.init()

WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Basic Game Concepts")

clock = pygame.time.Clock()

player_x = 100
player_y = 200
player_speed = 5

player_width = 50
player_height = 50

running = True

while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. INPUT
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed
    if keys[pygame.K_UP]:
        player_y -= player_speed
    if keys[pygame.K_DOWN]:
        player_y += player_speed

    # Keep player inside the window
    player_x = max(0, min(player_x, WIDTH - player_width))
    player_y = max(0, min(player_y, HEIGHT - player_height))

    # 3. DRAW
    screen.fill((25, 25, 40))

    player_rect = pygame.Rect(
        player_x, player_y, player_width, player_height
    )

    pygame.draw.rect(screen, (80, 180, 100), player_rect)

    # Example obstacle
    obstacle = pygame.Rect(500, 180, 100, 100)
    pygame.draw.rect(screen, (200, 80, 80), obstacle)

    # Basic collision detection
    if player_rect.colliderect(obstacle):
        pygame.draw.rect(screen, (255, 255, 255), obstacle, 5)

    pygame.display.flip()

    # 4. CONTROL SPEED
    clock.tick(60)

pygame.quit()
