import pygame
from frontend.display import Display
from frontend.animations import AnimationManager
from frontend.pet_controller import PetController
from backend.pet import Pet
from config import FPS

pygame.init()

display = Display()
screen = display.surface
clock = pygame.time.Clock()

manager = AnimationManager()
pet = Pet()
controller = PetController(manager, pet)

# Idle animations
manager.add_animation("idle_healthy", loop=True, priority=0)
manager.add_animation("idle_slightly_sick", loop=True, priority=0)
manager.add_animation("idle_sick", loop=True, priority=0)
manager.add_animation("idle_very_sick", loop=True, priority=0)

# Blink animations
manager.add_animation("blink_healthy", loop=False, priority=1)
manager.add_animation("blink_slightly_sick", loop=False, priority=1)
manager.add_animation("blink_sick", loop=False, priority=1)
manager.add_animation("blink_very_sick", loop=False, priority=1)

# Interaction animations
manager.add_animation("approach", loop=False, priority=2)
manager.add_animation("petting", loop=False, priority=3)
manager.add_animation("angry", loop=False, priority=3)
manager.add_animation("drunk", loop=False, priority=4)
manager.add_animation("celebrate", loop=False, priority=5)

# Sleep animations
manager.add_animation(
    "fall_asleep",
    loop=False,
    priority=6,
    nextAnimation="sleeping"
)

manager.add_animation("sleeping", loop=True, priority=6)
manager.add_animation("wake_up", loop=False, priority=8)

# Death
manager.add_animation("dead", loop=True, priority=10)

# Start animation
manager.play("idle_healthy")

# Initial sprite and collision rectangle
image = manager.get_frame()
rect = image.get_rect(center=(240, 155))

running = True

# Main loop
while running:
    dt = clock.tick(FPS)

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Keyboard input
        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                manager.play(manager.default_animation)

            elif event.key == pygame.K_2:
                manager.play("celebrate")

            elif event.key == pygame.K_3:
                manager.play("drunk")

            elif event.key == pygame.K_4:
                manager.play("angry")

            elif event.key == pygame.K_5:
                controller.sleep()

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

            elif event.key == pygame.K_s:
                controller.sleep()

            elif event.key == pygame.K_w:
                controller.wake_up()

            elif event.key == pygame.K_a:
                controller.on_approach()

            elif event.key == pygame.K_ESCAPE:
                running = False

        # Mouse / touchscreen input
        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                pos = display.touch_position(event.pos)

                if rect.collidepoint(pos):
                    controller.on_pet()

    # Update animation and pet behavior
    manager.update(dt)
    controller.update(dt)

    # Draw background
    screen.fill((220, 235, 200))

    # Draw pet
    image = manager.get_frame()
    rect = image.get_rect(center=(240, 155))

    screen.blit(image, rect)

    # Update display
    display.update()

pygame.quit()