import pygame

from frontend.display import Display
from frontend.animations import load_spritesheet
from config import FPS

pygame.init()

display = Display()
screen = display.surface
clock = pygame.time.Clock()

frames, durations = load_spritesheet("idle_healthy")

print("Anzahl Frames:", len(frames))
print("Framedauern:", durations)

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    screen.fill((220, 235, 200))

    image = frames[0]

    rect = image.get_rect(center=(240, 155))

    screen.blit(image, rect)

    display.update()

    clock.tick(FPS)

pygame.quit()