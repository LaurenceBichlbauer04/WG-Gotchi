
class Pet:
    def __init__(self, health = 100):
        self.set_health(health)

    def change_health(self, change):
        self.set_health(self.health + change)

    def set_health(self, health):
        self.health = max(0, min(100, health))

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

    def is_dead(self):
        return self.health <= 0
