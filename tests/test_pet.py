import pygame

from frontend.display import Display
from frontend.animations import load_spritesheet, Animation, AnimationManager
from frontend.pet_controller import PetController
from config import FPS

pygame.init()

display = Display()
screen = display.surface
clock = pygame.time.Clock()

manager = AnimationManager()
pet = PetController(manager)

manager.add_animation("idle_healthy")
manager.add_animation("drunk", False)
manager.add_animation("celebrate", False)
manager.add_animation("angry", False)
manager.add_animation("blink_healthy", False)

manager.add_animation("idle_healthy")
manager.add_animation("idle_slightly_sick")
manager.add_animation("idle_sick")
manager.add_animation("idle_very_sick")
manager.add_animation("dead")

manager.add_animation("blink_healthy", loop=False)
manager.add_animation("blink_slightly_sick", loop=False)
manager.add_animation("blink_sick", loop=False)
manager.add_animation("blink_very_sick", loop=False)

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

            elif event.key == pygame.K_6:
                pet.set_health(100)

            elif event.key == pygame.K_7:
                pet.set_health(60)

            elif event.key == pygame.K_8:
                pet.set_health(40)

            elif event.key == pygame.K_9:
                pet.set_health(10)

            elif event.key == pygame.K_0:
                pet.set_health(0)            

    
    pet.update(dt)
    manager.update(dt)

    screen.fill((220, 235, 200))

    image = manager.get_frame()
    rect = image.get_rect(center=(240, 155))

    screen.blit(image, rect)

    display.update()

pygame.quit()