"""
M6 Lesson 1 - Let's Begin with Pygame

Topics:
- Installing/importing Pygame
- Creating a game window
- Game loop
- Handling events
- Drawing simple shapes
- Updating the display

Run with: python M6_Lesson_1_Lets_Begin_with_Pygame.py
"""

import pygame

pygame.init()

WIDTH = 800
HEIGHT = 500

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Pygame Window")

clock = pygame.time.Clock()

running = True

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the background
    screen.fill((30, 30, 30))

    # Draw a rectangle
    pygame.draw.rect(screen, (50, 150, 250), (100, 150, 200, 100))

    # Draw a circle
    pygame.draw.circle(screen, (250, 200, 50), (500, 250), 50)

    # Show everything we drew
    pygame.display.flip()

    # Limit the game to 60 frames per second
    clock.tick(60)

pygame.quit()
