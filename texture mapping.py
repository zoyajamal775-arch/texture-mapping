import pygame
import sys

# Initialize pygame
pygame.init()

# Create window
WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Texture Mapping")

# Load image texture
texture = pygame.image.load("texture.jpg")

# Resize image to fit rectangle (optional)
texture = pygame.transform.scale(texture, (150, 150))

# Rectangle position
rect_x, rect_y = 125, 125

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill((200, 200, 200))

    # Draw texture on screen
    screen.blit(texture, (rect_x, rect_y))

    pygame.display.update()

# Exit pygame properly
pygame.quit()
sys.exit()
