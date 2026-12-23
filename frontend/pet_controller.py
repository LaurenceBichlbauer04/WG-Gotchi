import random


class PetController:

    def __init__(self, animation_manager):
        self.animation_manager = animation_manager
        self.blink_timer = 0
        self.blink_interval = random.randint(3000, 8000)
        self.health = 100
        self.health_state = "healthy"

    def update(self, dt):
        self.update_health_state()
        self.update_blink(dt)
        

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

        print(
        self.blink_timer,
        self.blink_interval,
        animation.frame_index,
        animation.frame_changed,
        self.animation_manager.default_blink_animation
        )

    def reset_blink_timer(self):
        self.blink_timer = 0
        self.blink_interval = random.randint(3000, 8000)

    def get_health_state(self):
        if self.health <= 0:
            return "dead"
        elif self.health <= 25:
            return "very_sick"
        elif self.health <= 50:
            return "sick"
        elif self.health <= 75:
            return "slightly_sick"
        else:
            return "healthy"

    def set_health(self, health):
        self.health = max(0, min(100, health))

    def update_health_state(self):
        health = self.get_health_state()

        if health == self.health_state:
            return

        self.health_state = health

        if health == "dead":
            self.animation_manager.default_animation = "dead"
            self.animation_manager.default_blink_animation = None
            self.animation_manager.play("dead")

            return

        self.animation_manager.default_animation = ("idle_"+health)
        self.animation_manager.default_blink_animation = ("blink_"+health)
        self.animation_manager.play("idle_"+health)
        self.reset_blink_timer()

        
        

        