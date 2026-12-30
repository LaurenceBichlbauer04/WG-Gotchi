from config import DAILY_POINTS, WEEKLY_POINTS
from datetime import date, datetime, time, timedelta

class GameLogic:
    def __init__(self, pet, task_manager):
        self.pet= pet
        self.task_manager = task_manager
        self.last_day = date.today()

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

    def check_date(self):
        if self.last_day < date.today():
            if date.today().weekday() == 1:
                self.finish_period("weekly")

            self.finish_period("daily")
            self.task_manager.choose_daily_task()
            self.last_day = date.today()
            return True
        return False

    def get_day_time_left(self):
        tomorrow = date.today() + timedelta(days=1)
        return datetime.combine(tomorrow, time.min) - datetime.now()

    def get_week_time_left(self):
        days_left = 7 - (date.today().weekday() - 1) % 7
        return datetime.combine((date.today() + timedelta(days=days_left)), time.min) - datetime.now()        
