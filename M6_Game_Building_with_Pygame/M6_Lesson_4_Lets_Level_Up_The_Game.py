"""
M6 Lesson 4 - Let's Level Up the Game

Topics:
- Score
- Lives
- Game states
- Text on screen
- Increasing difficulty
- Collision handling
"""

import random
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Level Up Game")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 64)

player = pygame.Rect(100, HEIGHT // 2, 50, 50)
player_speed = 6

enemy = pygame.Rect(700, random.randint(0, HEIGHT - 40), 40, 40)
enemy_speed = 4

score = 0
lives = 3

game_over = False

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player.topleft = (100, HEIGHT // 2)
                enemy.topleft = (700, random.randint(0, HEIGHT - 40))
                score = 0
                lives = 3
                enemy_speed = 4
                game_over = False

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            player.y -= player_speed
        if keys[pygame.K_DOWN]:
            player.y += player_speed
        if keys[pygame.K_LEFT]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        player.clamp_ip(screen.get_rect())

        enemy.x -= enemy_speed

        # Enemy reaches the left side.
        if enemy.right < 0:
            enemy.x = WIDTH
            enemy.y = random.randint(0, HEIGHT - enemy.height)

            score += 1

            # Increase difficulty every 5 points.
            if score % 5 == 0:
                enemy_speed += 1

        # Collision
        if player.colliderect(enemy):
            lives -= 1

            enemy.x = WIDTH
            enemy.y = random.randint(0, HEIGHT - enemy.height)

            if lives <= 0:
                game_over = True

    screen.fill((25, 25, 35))

    pygame.draw.rect(screen, (70, 180, 100), player)
    pygame.draw.rect(screen, (220, 70, 70), enemy)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))

    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (20, 55))

    if game_over:
        game_over_text = big_font.render("GAME OVER", True, (255, 255, 255))
        restart_text = font.render("Press R to restart", True, (255, 255, 255))

        screen.blit(
            game_over_text,
            game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        )
        screen.blit(
            restart_text,
            restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30))
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
