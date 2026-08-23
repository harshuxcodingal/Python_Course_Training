"""
M6 Lesson 5 - Space Invader Project - Part 1

This is a beginner-friendly Space Invader foundation.

Topics:
- Player spaceship
- Keyboard movement
- Bullets
- Enemies
- Basic game loop
- Collision detection
"""

import random
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader - Part 1")

clock = pygame.time.Clock()

# Player
player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 70, 50, 40)
player_speed = 6

# Bullets
bullets = []
bullet_speed = 8

# Enemies
enemies = []

for row in range(3):
    for column in range(8):
        enemy = pygame.Rect(
            100 + column * 80,
            80 + row * 60,
            40,
            30
        )
        enemies.append(enemy)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Shoot when SPACE is pressed.
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = pygame.Rect(
                    player.centerx - 3,
                    player.top - 10,
                    6,
                    15
                )
                bullets.append(bullet)

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player.x -= player_speed

    if keys[pygame.K_RIGHT]:
        player.x += player_speed

    player.clamp_ip(screen.get_rect())

    # Move bullets upward
    for bullet in bullets[:]:
        bullet.y -= bullet_speed

        if bullet.bottom < 0:
            bullets.remove(bullet)

    # Draw
    screen.fill((10, 10, 25))

    pygame.draw.rect(screen, (70, 180, 100), player)

    for bullet in bullets:
        pygame.draw.rect(screen, (250, 250, 80), bullet)

    for enemy in enemies:
        pygame.draw.rect(screen, (220, 80, 80), enemy)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
