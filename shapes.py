import pygame
import sys

pygame.init()

# Make a window
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("My First Pygame Window")

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Fill window with black
    screen.fill((30, 30, 30))

     # --- DRAW SHAPES HERE ---

    # Blue rectangle: (x, y, width, height)
    pygame.draw.rect(screen, (0, 0, 255), (50, 50, 150, 100))

    # Red circle: (center_x, center_y), radius
    pygame.draw.circle(screen, (255, 0, 0), (400, 200), 50)

    # Green line: from (x1, y1) to (x2, y2), thickness
    pygame.draw.line(screen, (0, 255, 0), (0, 0), (600, 400), 5)
    

    # Update display
    pygame.display.flip()

pygame.quit()
sys.exit()
