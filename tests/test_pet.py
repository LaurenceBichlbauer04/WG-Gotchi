import pygame

from frontend.display import Display
from frontend.animations import load_spritesheet, Animation, AnimationManager
from config import FPS

pygame.init()

display = Display()
screen = display.surface
clock = pygame.time.Clock()

manager = AnimationManager()



manager.add_animation("idle_healthy")
manager.add_animation("drunk")
manager.add_animation("celebrate")
manager.add_animation("angry")

manager.play("idle_healthy")
# print("Anzahl Frames:", len(frames))
# print("Framedauern:", durations)

running = True

while running:
    dt = clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                manager.play("idle_healthy")

            elif event.key == pygame.K_2:
                manager.play("celebrate")

            elif event.key == pygame.K_3:
                manager.play("drunk")

            elif event.key == pygame.K_4:
                manager.play("angry")

            elif event.key == pygame.K_5:
                manager.play("sleeping")

    
    manager.update(dt)

    screen.fill((220, 235, 200))

    image = manager.get_frame()
    rect = image.get_rect(center=(240, 155))

    screen.blit(image, rect)

    display.update()

pygame.quit()