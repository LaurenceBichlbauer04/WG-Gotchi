from datetime import date, timedelta

import backend.game_logic as game_logic
from backend.pet import Pet
from backend.tasks import TaskManager
from config import DAILY_POINTS, WEEKLY_POINTS


class FakeDate(date):
    fake_today = date(2026, 12, 30)

    @classmethod
    def today(cls):
        return cls.fake_today


def create_game():
    task_manager = TaskManager()
    task_manager.add_task("Kochen", "daily")
    task_manager.add_task("Staubsaugen", "daily")
    task_manager.add_task("Bad putzen", "weekly")
    task_manager.choose_daily_task()
    return game_logic.GameLogic(Pet(100), task_manager)


def check(name, result, expected):
    if result == expected:
        print("OK    ", name)
    else:
        print("FEHLER", name, "| erwartet:", expected, "| bekommen:", result)


# 1. Countdowns with the real time
game = create_game()
print("Bis Mitternacht:", game.get_day_time_left())
print("Bis Dienstag:   ", game.get_week_time_left())

# After a restart last_day can be yesterday
game.last_day = date.today() - timedelta(days=1)
check("Countdown bleibt nach Neustart positiv",
      game.get_day_time_left() > timedelta(0), True)

# From here on, the test decides which day it is
real_date = game_logic.date
game_logic.date = FakeDate

# 2. Same day: nothing happens
FakeDate.fake_today = date(2026, 12, 30)
game = create_game()
check("Gleicher Tag gibt False", game.check_date(), False)
check("Gleicher Tag kostet nichts", game.pet.health, 100)

# 3. New day, daily task still open
FakeDate.fake_today = date(2026, 12, 31)
check("Neuer Tag gibt True", game.check_date(), True)
check("Offene Tagesaufgabe kostet Punkte", game.pet.health, 100 - DAILY_POINTS)
check("last_day ist jetzt heute", game.last_day, date(2026, 12, 31))
check("Zweiter Aufruf gibt False", game.check_date(), False)
check("Genau eine Tagesaufgabe offen",
      len(game.task_manager.get_open_tasks("daily")), 1)

# 4. Monday is still part of the week
FakeDate.fake_today = date(2027, 1, 3)
game = create_game()
FakeDate.fake_today = date(2027, 1, 4)
game.check_date()
check("Montag: Woche läuft noch", game.pet.health, 100 - DAILY_POINTS)

# 5. Tuesday: the week is over
FakeDate.fake_today = date(2027, 1, 5)
game.check_date()
check("Dienstag: Woche wird abgerechnet",
      game.pet.health, 100 - 2 * DAILY_POINTS - WEEKLY_POINTS)

game_logic.date = real_date