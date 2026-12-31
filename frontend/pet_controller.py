import random

from config import SLEEP_TIME


class PetController:

    def __init__(self, animation_manager, pet):
        self.animation_manager = animation_manager
        self.pet = pet
        self.blink_timer = 0
        self.blink_interval = random.randint(3000, 8000)
        self.health_state = "healthy"
        self.dark = False

        self.inactivity_timer = 0
        self.sleep_interval = SLEEP_TIME

    def update(self, dt):
        self.update_health_state()
        self.update_blink(dt)
        self.update_sleep(dt)
        

    def update_blink(self, dt):
        if self.animation_manager.current_animation != self.animation_manager.default_animation:
            return

        if self.animation_manager.default_blink_animation is None:
            return
        
        self.blink_timer += dt

        animation = self.animation_manager.animations[self.animation_manager.current_animation]

        if self.blink_timer >= self.blink_interval and animation.frame_index == 0 and animation.frame_changed:
            self.animation_manager.play(self.animation_manager.default_blink_animation)
            self.reset_blink_timer()

        

    def reset_blink_timer(self):
        self.blink_timer = 0
        self.blink_interval = random.randint(3000, 8000)

    def update_health_state(self):
        health = self.pet.get_health_state()
        old_health = self.health_state

        if health == old_health:
            return
        
        self.health_state = health

        if health == "dead":
            self.animation_manager.default_animation = "dead"
            self.animation_manager.default_blink_animation = None
            self.animation_manager.play("dying", True)
            return


        self.animation_manager.default_animation = ("idle_"+health)
        self.animation_manager.default_blink_animation = ("blink_"+health)

        if (self.animation_manager.current_animation == ("idle_"+old_health) 
            or self.animation_manager.current_animation in ("dying", "dead")):

            self.animation_manager.play("idle_"+health , True)

        self.reset_blink_timer()

    def update_sleep(self, dt):
        if not self.dark:
            return
        if self.animation_manager.current_animation != self.animation_manager.default_animation:
            return

        if self.pet.is_dead():
            return
        
        if self.animation_manager.current_animation in ("fall_asleep", "sleeping", "wake_up"):
            return

        self.inactivity_timer += dt

        if self.inactivity_timer >= self.sleep_interval:
            self.sleep()
            self.reset_inactivity_timer()

    def sleep(self):
        if self.pet.is_dead():
            return

        if self.animation_manager.current_animation in ("fall_asleep", "sleeping", "wake_up"):
            return
        
        self.animation_manager.play("fall_asleep")


    def wake_up(self):
        if self.animation_manager.current_animation in ("fall_asleep", "sleeping"):
            self.reset_inactivity_timer()
            self.animation_manager.play("wake_up")

    def reset_inactivity_timer(self):
        self.inactivity_timer = 0

    def on_approach(self):
        if self.pet.is_dead():
            return

        self.wake_up()

        self.reset_inactivity_timer()

        if self.animation_manager.current_animation == "wake_up":
            return
        
        self.animation_manager.play("approach")


    def on_pet(self):
        if self.pet.is_dead():
            return

        self.reset_inactivity_timer()
        self.wake_up()

        if self.animation_manager.current_animation == "wake_up":
                    return

        self.animation_manager.play("petting")

    def set_dark(self, dark):
        if dark == self.dark:
            return
        self.dark = dark
        self.reset_inactivity_timer()
        self.wake_up()

    def on_task_done(self):
        self.reset_inactivity_timer()
        self.wake_up()
        if self.animation_manager.current_animation == "wake_up":
            return
        self.animation_manager.play("celebrate")

        


            
            

        