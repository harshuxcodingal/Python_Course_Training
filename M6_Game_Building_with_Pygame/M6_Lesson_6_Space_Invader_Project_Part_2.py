"""
M6 Lesson 6 - Space Invader Project - Part 2

Completed beginner Space Invader project.

Topics:
- Enemy movement
- Bullets
- Collision detection
- Score
- Lives
- Game over
- Restarting the game
"""

import random
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invader - Part 2")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 64)


def create_enemies():
    enemies = []

    for row in range(3):
        for column in range(8):
            enemies.append(
                pygame.Rect(
                    100 + column * 80,
                    70 + row * 55,
                    40,
                    30
                )
            )

    return enemies


def reset_game():
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 60, 50, 35)

    bullets = []
    enemies = create_enemies()

    enemy_direction = 1
    enemy_speed = 1

    score = 0
    lives = 3

    return (
        player,
        bullets,
        enemies,
        enemy_direction,
        enemy_speed,
        score,
        lives
    )


(
    player,
    bullets,
    enemies,
    enemy_direction,
    enemy_speed,
    score,
    lives
) = reset_game()

player_speed = 6
bullet_speed = 9

game_over = False
won = False

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over and not won:
                bullet = pygame.Rect(
                    player.centerx - 3,
                    player.top - 12,
                    6,
                    15
                )
                bullets.append(bullet)

            if event.key == pygame.K_r and (game_over or won):
                (
                    player,
                    bullets,
                    enemies,
                    enemy_direction,
                    enemy_speed,
                    score,
                    lives
                ) = reset_game()

                game_over = False
                won = False

    if not game_over and not won:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        player.clamp_ip(screen.get_rect())

        # Move bullets
        for bullet in bullets[:]:
            bullet.y -= bullet_speed

            if bullet.bottom < 0:
                bullets.remove(bullet)

        # Move enemies horizontally
        move_down = False

        for enemy in enemies:
            enemy.x += enemy_direction * enemy_speed

            if enemy.left <= 0 or enemy.right >= WIDTH:
                move_down = True

        if move_down:
            enemy_direction *= -1

            for enemy in enemies:
                enemy.y += 15

        # Bullet vs enemy collision
        for bullet in bullets[:]:
            hit_enemy = None

            for enemy in enemies:
                if bullet.colliderect(enemy):
                    hit_enemy = enemy
                    break

            if hit_enemy is not None:
                bullets.remove(bullet)
                enemies.remove(hit_enemy)

                score += 10

        # Enemy reaches player area
        for enemy in enemies:
            if enemy.bottom >= player.top:
                game_over = True

        # Win condition
        if not enemies:
            won = True

    # Draw
    screen.fill((8, 8, 25))

    pygame.draw.rect(screen, (70, 190, 110), player)

    for bullet in bullets:
        pygame.draw.rect(screen, (250, 230, 80), bullet)

    for enemy in enemies:
        pygame.draw.rect(screen, (220, 70, 80), enemy)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))

    screen.blit(score_text, (20, 20))
    screen.blit(lives_text, (20, 55))

    if game_over:
        text = big_font.render("GAME OVER", True, (255, 255, 255))
        restart = font.render("Press R to restart", True, (255, 255, 255))

        screen.blit(
            text,
            text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        )
        screen.blit(
            restart,
            restart.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 35))
        )

    elif won:
        text = big_font.render("YOU WIN!", True, (255, 255, 255))
        restart = font.render("Press R to play again", True, (255, 255, 255))

        screen.blit(
            text,
            text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        )
        screen.blit(
            restart,
            restart.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 35))
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
