from datetime import date

import pygame
from frontend.display import Display
from frontend.animations import AnimationManager
from frontend.pet_controller import PetController
from backend.game_logic import GameLogic
from backend.tasks import TaskManager
from backend.pet import Pet
from backend.storage import save_game, load_game
from frontend.screens.home import HomeScreen
from config import FPS, PET_POSITION, DAILY_TASKS, WEEKLY_TASKS

class Game:
    def __init__(self):
        pygame.init()
        self.running = True
        self.display = Display()
        self.screen = self.display.surface
        self.home_screen = HomeScreen(self.screen)
        self.clock = pygame.time.Clock()

        self.animation_manager = AnimationManager()
        self.pet = Pet()
        self.pet_controller = PetController(self.animation_manager, self.pet)

        self.task_manager = TaskManager()

        self.game_logic = GameLogic(self.pet, self.task_manager)

        self.load_tasks()
        self.load_file()
        self.load_animations()
        self.animation_manager.play("idle_healthy")

        image = self.animation_manager.get_frame()
        self.rect = image.get_rect(center=PET_POSITION)

        self.print_status()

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
        self.animation_manager.add_animation(
            "dying",
            loop=False,
            priority=10,
            nextAnimation="dead"
        )

        self.animation_manager.add_animation("dead", loop=True, priority=10)

    def load_tasks(self):
        for name in DAILY_TASKS:
            self.task_manager.add_task(name, "daily")

        for name in WEEKLY_TASKS:
            self.task_manager.add_task(name, "weekly")

        self.task_manager.choose_daily_task()

    def save_file(self):
        tasks = []
        for task in self.task_manager.tasks:
            tasks.append({
                "name": task.name,
                "done": task.done,
                "active": task.active
            })

        save_game({
            "health": self.pet.health,
            "last_day": self.game_logic.last_day.isoformat(),
            "tasks": tasks
        })

    def load_file(self):
        data = load_game()
        if data is None:
            return

        self.pet.set_health(data["health"])

        if "last_day" in data:
            self.game_logic.last_day = date.fromisoformat(data["last_day"])

        for saved_task in data["tasks"]:
            for task in self.task_manager.tasks:
                if task.name == saved_task["name"]:
                    task.done = saved_task["done"]
                    task.active = saved_task["active"]

    def print_status(self):
        daily = [task.name for task in self.task_manager.get_open_tasks("daily")]
        weekly = [task.name for task in self.task_manager.get_open_tasks("weekly")]

        print("Health:", self.pet.health)
        print("Open daily tasks:", daily)
        print("Open weekly tasks:", weekly)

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
        
                # Complete the first open daily task
                elif event.key == pygame.K_t:
                    open_tasks = self.task_manager.get_open_tasks("daily")
                    if open_tasks:
                        self.game_logic.complete_task(open_tasks[0])
                        self.animation_manager.play("celebrate")
                    self.save_file()
                    self.print_status()
        
                # New day
                elif event.key == pygame.K_n:
                    self.game_logic.finish_period("daily")
                    self.task_manager.choose_daily_task()
                    self.save_file()
                    self.print_status()
        
                # New week
                elif event.key == pygame.K_m:
                    self.game_logic.finish_period("weekly")
                    self.save_file()
                    self.print_status()
        
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
        
            # Mouse / touchscreen input
            elif event.type == pygame.MOUSEBUTTONDOWN:
        
                if event.button == 1:
                    pos = self.display.touch_position(event.pos)
                    task = self.home_screen.get_touched_task(pos, self.task_manager.get_daily_task(),
                                                      self.task_manager.get_tasks("weekly"))
                    if  task is not None:
                        self.complete_task(task)
                    if self.rect.collidepoint(pos):
                        self.pet_controller.on_pet()

    def update(self, dt):
        self.animation_manager.update(dt)
        self.pet_controller.set_dark(self.home_screen.is_night())
        self.pet_controller.update(dt)

        if self.game_logic.check_date():
            self.save_file()

    def draw(self):
        # Draw background
        self.home_screen.draw_background()
        self.home_screen.draw_night()
        self.home_screen.draw_clock()
        self.home_screen.draw_health(self.pet.health)
        self.home_screen.draw_countdown(self.game_logic.get_day_time_left(),
                                        self.game_logic.get_week_time_left())
        self.home_screen.draw_window()
        self.home_screen.draw_rug()
        self.home_screen.draw_torge(52)
        self.home_screen.draw_torge(428)
        # Draw pet
        image = self.animation_manager.get_frame()
        self.rect = image.get_rect(center=PET_POSITION)
        self.screen.blit(image, self.rect)

        # Draw Tasks
        self.home_screen.draw_tasks(self.task_manager.get_daily_task(), 
                                    self.task_manager.get_tasks("weekly"))
        
        # Update display
        self.display.update()


    def complete_task(self, task):
        if not self.game_logic.complete_task(task):
            return
        
        self.pet_controller.on_task_done()
        self.save_file()
        self.print_status()


    def run(self):
        while self.running:
            dt = self.clock.tick(FPS)
            self.handle_events()
            self.update(dt)
            self.draw()

        self.save_file()
        pygame.quit()

    




# Start Game
if __name__ == "__main__":
    game = Game()
    game.run()

