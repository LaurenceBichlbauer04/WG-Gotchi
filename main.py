import pygame
from frontend.display import Display
from frontend.animations import AnimationManager
from frontend.pet_controller import PetController
from backend.pet import Pet
from config import FPS, PET_POSITION

class Game:
    def __init__(self):
        pygame.init()
        self.running = True
        self.display = Display()
        self.screen = self.display.surface
        self.clock = pygame.time.Clock()

        self.animation_manager = AnimationManager()
        self.pet = Pet()
        self.pet_controller = PetController(self.animation_manager, self.pet)

        self.load_animations()
        self.animation_manager.play("idle_healthy")

        image = self.animation_manager.get_frame()
        self.rect = image.get_rect(center=PET_POSITION)
        


    def load_animations(self):
        # Idle animations
        self.animation_manager.add_animation("idle_healthy", loop=True, priority=0)
        self.animation_manager.add_animation("idle_slightly_sick", loop=True, priority=0)
        self.animation_manager.add_animation("idle_sick", loop=True, priority=0)
        self.animation_manager.add_animation("idle_very_sick", loop=True, priority=0)

        # Blink animations
        self.animation_manager.add_animation("blink_healthy", loop=False, priority=1)
        self.animation_manager.add_animation("blink_slightly_sick", loop=False, priority=1)
        self.animation_manager.add_animation("blink_sick", loop=False, priority=1)
        self.animation_manager.add_animation("blink_very_sick", loop=False, priority=1)

        # Interaction animations
        self.animation_manager.add_animation("approach", loop=False, priority=2)
        self.animation_manager.add_animation("petting", loop=False, priority=3)
        self.animation_manager.add_animation("angry", loop=False, priority=3)
        self.animation_manager.add_animation("drunk", loop=False, priority=4)
        self.animation_manager.add_animation("celebrate", loop=False, priority=5)

        # Sleep animations
        self.animation_manager.add_animation(
            "fall_asleep",
            loop=False,
            priority=6,
            nextAnimation="sleeping"
        )

        self.animation_manager.add_animation("sleeping", loop=True, priority=6)
        self.animation_manager.add_animation("wake_up", loop=False, priority=8)

        # Death
        self.animation_manager.add_animation("dead", loop=True, priority=10)

    def handle_events(self):
        for event in pygame.event.get():
        
            if event.type == pygame.QUIT:
                self.running = False
        
            # Keyboard input
            elif event.type == pygame.KEYDOWN:
        
                if event.key == pygame.K_1:
                    self.animation_manager.play(self.animation_manager.default_animation)
        
                elif event.key == pygame.K_2:
                    self.animation_manager.play("celebrate")
        
                elif event.key == pygame.K_3:
                    self.animation_manager.play("drunk")
        
                elif event.key == pygame.K_4:
                    self.animation_manager.play("angry")
        
                elif event.key == pygame.K_5:
                    self.pet_controller.sleep()
        
                elif event.key == pygame.K_6:                        
                    self.pet.set_health(100)
        
                elif event.key == pygame.K_7:
                    self.pet.set_health(60)
        
                elif event.key == pygame.K_8:
                    self.pet.set_health(40)
        
                elif event.key == pygame.K_9:
                    self.pet.set_health(10)
        
                elif event.key == pygame.K_0:
                    self.pet.set_health(0)
        
                elif event.key == pygame.K_s:
                    self.pet_controller.sleep()
        
                elif event.key == pygame.K_w:
                    self.pet_controller.wake_up()
    
                elif event.key == pygame.K_a:
                    self.pet_controller.on_approach()
        
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
        
            # Mouse / touchscreen input
            elif event.type == pygame.MOUSEBUTTONDOWN:
        
                if event.button == 1:
                    pos = self.display.touch_position(event.pos)
        
                    if self.rect.collidepoint(pos):
                        self.pet_controller.on_pet()

    def update(self, dt):
        self.animation_manager.update(dt)
        self.pet_controller.update(dt)

    def draw(self):
        # Draw background
        self.screen.fill((220, 235, 200))
        
        # Draw pet
        image = self.animation_manager.get_frame()
        self.rect = image.get_rect(center=(240, 155))
        
        self.screen.blit(image, self.rect)
        
        # Update display
        self.display.update()

    def run(self):
        if not self.running:
            pygame.quit()

        dt = self.clock.tick(FPS)
        self.handle_events()
        self.update(dt)
        self.draw()

