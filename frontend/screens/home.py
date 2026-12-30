import pygame
from config import WIDTH, FONT_FILE
from datetime import datetime

DAILY_RECT = pygame.Rect(8, 266, 178, 48)
WEEKLY_RECTS = [
    pygame.Rect(194, 266, 68, 48),
    pygame.Rect(264, 266, 68, 48),
    pygame.Rect(334, 266, 68, 48),
    pygame.Rect(404, 266, 68, 48),
]

def format_time(time):
    days = time.days
    hours = time.seconds // 3600
    minutes = time.seconds % 3600 // 60
    if days == 0:
        return (f"{hours} h {minutes} m")
    return (f"{days} d {hours} h {minutes} m")

class HomeScreen:
    def __init__(self, screen):
        self.screen = screen
        self.font_big = pygame.font.Font(FONT_FILE, 50)
        self.font_medium = pygame.font.Font(FONT_FILE, 40)
        self.font_small = pygame.font.Font(FONT_FILE, 20)

    def draw_background(self):
        # Wall
        self.screen.fill((112, 108, 126))

        # Stones
        for row in range(7):
            y = -24 + row * 30

            if row % 2 == 1:
                start = -30
            else:
                start = 0

            for x in range(start, WIDTH, 60):
                pygame.draw.rect(self.screen, (90, 86, 104), (x, y, 60, 30), 2)

        # Floor
        self.screen.fill((74, 68, 86), (0, 186, 480, 134))

        # Dark edge
        self.screen.fill((56, 50, 66), (0, 180, 480, 7))

    def draw_clock(self):
        week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        self.screen.fill((44, 42, 54), (168, 0, 4, 14))
        self.screen.fill((44, 42, 54), (308, 0, 4, 14))
        self.screen.fill((58, 38, 30), (152, 14, 176, 74))
        self.screen.fill((140, 94, 58), (156, 18, 168, 66))
        self.screen.fill((36, 28, 30), (160, 22, 160, 58))

        now = datetime.now()
        text = self.font_big.render(now.strftime("%H:%M"), False, (255, 170, 90))
        self.screen.blit(text, text.get_rect(center=(240, 43)))

        text2 = self.font_small.render(week[now.weekday()], False, (255, 170, 90))
        self.screen.blit(text2, text2.get_rect(center=(240, 70)))

    def draw_health(self, health):
        heart = [
            ".####....####.",
            "######..######",
            "##############",
            "##############",
            "##############",
            "##############",
            ".############.",
            "..##########..",
            "...########...",
            "....######....",
            ".....####.....",
            "......##......",
        ]
        # Chains
        self.screen.fill((44, 42, 54), (360, 0, 4, 14))
        self.screen.fill((44, 42, 54), (446, 0, 4, 14))

        # Board
        self.screen.fill((58, 38, 30), (344, 14, 122, 74))
        self.screen.fill((140, 94, 58), (348, 18, 114, 66))

        # Empty health bar
        self.screen.fill((58, 38, 30), (354, 58, 102, 18))
        self.screen.fill((90, 58, 40), (356, 60, 98, 14))

        row_  = len(heart)
        col_ = len(heart[0])
        for row in range(row_):
            for col in range(col_):
                if heart[row][col] =='#':
                    x = 354 + col * 2
                    y = 26 + row * 2
                    pygame.draw.rect(self.screen, (226, 60, 76), (x, y, 2, 2))

        
        text = self.font_medium.render(str(health), False, (255, 170, 90))
        self.screen.blit(text, text.get_rect(midright=(454, 37)))

         # Filled health bar
        self.screen.fill((226, 60, 76), (356, 60, 98 * health // 100, 14))

    def draw_countdown(self, day_left, week_left):
        time_day = format_time(day_left)
        time_week = format_time(week_left)

        self.screen.fill((58, 38, 30), (0, 242, 480, 78))
        self.screen.fill((110, 72, 46), (0, 242, 480, 2))

        text_day = self.font_small.render(f"Daily Task: {time_day}", False, (250, 232, 196))
        self.screen.blit(text_day, text_day.get_rect(midleft=(10, 256)))

        text_week = self.font_small.render(f"Weekly Tasks: {time_week}", False, (250, 232, 196))
        self.screen.blit(text_week, text_week.get_rect(midright=(420, 256)))

    def draw_tile(self, rect, text, done, color):
        if done:
            color = (96, 158, 92)

        self.screen.fill(color, rect)
        pygame.draw.rect(self.screen, (232, 196, 110), rect, 2)
        text_tile = self.font_small.render(text, False, (250, 232, 196))
        self.screen.blit(text_tile, text_tile.get_rect(center=rect.center))

    def draw_tasks(self, daily_task, weekly_tasks):
        self.draw_tile(DAILY_RECT, daily_task.name, daily_task.done, (140, 94, 58))

        for i in range(len(weekly_tasks)):
            task = weekly_tasks[i]
            self.draw_tile(WEEKLY_RECTS[i], task.name.split()[0], task.done, (150, 42, 62))

