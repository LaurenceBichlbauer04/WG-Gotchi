import pygame
from config import HEIGHT, WIDTH, FONT_FILE, ICON_DIR
from datetime import datetime

DAILY_RECT = pygame.Rect(8, 266, 178, 48)
WEEKLY_RECTS = [
    pygame.Rect(194, 266, 68, 48),
    pygame.Rect(264, 266, 68, 48),
    pygame.Rect(334, 266, 68, 48),
    pygame.Rect(404, 266, 68, 48),
]

ICON_FILES = {
    "Kochen": "kochen.png",
    "Staubsaugen": "staubsaugen.png",
    "Zimmer aufräumen": "zimmer.png",
    "Müll wegbringen": "muell.png",
    "Bier trinken": "bier.png",
    "Bad putzen": "bad.png",
    "Boden putzen": "boden.png",
    "Klo putzen": "klo.png",
    "Küche putzen": "kueche.png",
}

def format_time(time):
    days = time.days
    hours = time.seconds // 3600
    minutes = time.seconds % 3600 // 60
    if days == 0:
        return (f"{hours} h {minutes} m")
    return (f"{days} d {hours} h {minutes} m")

class HomeScreen:
    def __init__(self, screen : pygame.Surface):
        self.screen = screen
        self.font_big = pygame.font.Font(FONT_FILE, 50)
        self.font_medium = pygame.font.Font(FONT_FILE, 40)
        self.font_small = pygame.font.Font(FONT_FILE, 20)

        self.icon_done = pygame.image.load(ICON_DIR / "done.png").convert_alpha()
        self.icons = {}
        for name, file in ICON_FILES.items():
            self.icons[name] = pygame.image.load(ICON_DIR / file).convert_alpha()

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

    def draw_tile(self, rect, task, color):
        icon = self.icons[task.name]
        if task.done:
            color = (96, 158, 92)
            icon = self.icon_done

        self.screen.fill(color, rect)
        pygame.draw.rect(self.screen, (232, 196, 110), rect, 2)
        if task.kind == "weekly":
            icon_rect = icon.get_rect(center=(rect.centerx, rect.y + 17))
            self.screen.blit(icon, icon_rect)
            txt = task.name.split()
            text_tile = self.font_small.render(txt[0], False, (250, 232, 196))
            text_rect = text_tile.get_rect(center=(rect.centerx, rect.y + 38))
            self.screen.blit(text_tile, text_rect)
        else:
            icon_rect = icon.get_rect(center=(rect.x + 24, rect.centery))
            self.screen.blit(icon, icon_rect)

            txt = task.name.split()
            if len(txt) == 1:
                text_tile = self.font_small.render(txt[0], False, (250, 232, 196))
                text_rect = text_tile.get_rect(midleft=(rect.x + 52, rect.centery))
                self.screen.blit(text_tile, text_rect)
            else:
                text_tile = self.font_small.render(txt[0], False, (250, 232, 196))
                text_rect = text_tile.get_rect(midleft=(rect.x + 52, rect.y + 14))
                self.screen.blit(text_tile, text_rect)
                text_tile = self.font_small.render(txt[1], False, (250, 232, 196))
                text_rect = text_tile.get_rect(midleft=(rect.x + 52, rect.y + 34))
                self.screen.blit(text_tile, text_rect)

    def draw_tasks(self, daily_task, weekly_tasks):
        self.draw_tile(DAILY_RECT, daily_task,  (140, 94, 58))

        for i in range(len(weekly_tasks)):
            self.draw_tile(WEEKLY_RECTS[i], weekly_tasks[i], (150, 42, 62))

    def get_touched_task(self, pos, daily_task, weekly_tasks):
        if DAILY_RECT.collidepoint(pos):
            return daily_task

        for i in range(len(weekly_tasks)):
            if WEEKLY_RECTS[i].collidepoint(pos):
                return weekly_tasks[i]

        return None

    def is_night(self):
        # if datetime.now().hour > 19 or datetime.now().hour < 8:
        #     return True
        if datetime.now().second < 30:
            return True
        return False

    def draw_window(self):
        self.screen.fill((46, 42, 56), (14, 14, 122, 104))
        self.screen.fill((70, 66, 82), (16, 16, 118, 100))

        if self.is_night():
            self.screen.fill((30, 36, 78), (22, 22, 106, 88))
            pygame.draw.circle(self.screen, (250, 232, 196), center=(88, 42), radius= 10)
            pygame.draw.circle(self.screen, (30, 36, 78), center=(83, 38), radius= 9)
            stars = [(34, 34), (62, 56), (34, 88), (84, 86), (114, 78)]
            for i in stars:
                pygame.draw.rect(self.screen, (250, 232, 196), (i[0], i[1], 3, 3))

        else:
            self.screen.fill((246, 150, 110), (22, 22, 106, 45))
            self.screen.fill((250, 186, 120), (22, 67, 106, 43))
            pygame.draw.circle(self.screen, (255, 232, 150), center=(50, 83), radius= 16)
            mountains = [(22, 109), (62, 82), (92, 100), (112, 87), (127, 98), (127, 109)]
            pygame.draw.polygon(self.screen, (120, 96, 130), mountains)

        bars = [
                (46, 22, 5, 88),
                (73, 22, 5, 88),
                (100, 22, 5, 88),
                (22, 62, 106, 5),
            ]
        for i in bars:
            self.screen.fill((40, 38, 48), (i[0], i[1], i[2], i[3]))

    def draw_rug(self):
        pygame.draw.ellipse(self.screen, (122, 34, 54), (110, 205, 260, 35))
        pygame.draw.ellipse(self.screen, (206, 160, 84), (122, 209, 236, 27), width= 2)

    def draw_night(self):
        if self.is_night():
            night = pygame.Surface((WIDTH, HEIGHT))
            night.fill((20, 20, 72))
            night.set_alpha(150)
            self.screen.blit(night, (0, 0))

    def draw_torge(self, x):
        if self.is_night():
            pygame.draw.circle(self.screen, (104, 78, 84), center=(x, 146), radius= 30)
            pygame.draw.circle(self.screen, (134, 98, 84), center=(x, 146), radius= 20)

        self.screen.fill((60, 58, 70), (x - 7, 162, 14, 5))
        self.screen.fill((104, 66, 42), (x - 3, 152, 6, 32))
        flame_out = [(x, 123), (x + 9, 151), (x - 9, 151)]
        flame_in = [(x, 137), (x + 4, 151), (x - 4, 151)]
        
        pygame.draw.polygon(self.screen, (244, 140, 50), flame_out)
        pygame.draw.polygon(self.screen, (255, 222, 120), flame_in)

    


        

        
