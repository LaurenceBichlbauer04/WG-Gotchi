from config import DAILY_POINTS, WEEKLY_POINTS

class GameLogic:
    def __init__(self, pet, task_manager):
        self.pet= pet
        self.task_manager = task_manager

    def complete_task(self, task):
        if not task.complete():
            return False
        if task.kind == "weekly":
            self.pet.change_health(WEEKLY_POINTS)
        else:
            self.pet.change_health(DAILY_POINTS)
        return True

    def finish_period(self, kind):
        list_open = self.task_manager.get_open_tasks(kind)
        count = len(list_open)
        if kind == "weekly":
            self.pet.change_health(-(WEEKLY_POINTS*count))
        else:
            self.pet.change_health(-(DAILY_POINTS*count))

        self.task_manager.reset_tasks(kind)
