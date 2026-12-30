from pathlib import Path

WIDTH = 480
HEIGHT = 320
FPS = 30

EMULATOR = True
SCALE = 2

# Gotchi
SPRITE_SCALE = 2
PET_POSITION = (240, 155)
SLEEP_TIME = 300000

# Dateipfade
BASE_DIR = Path(__file__).resolve().parent
ASSET_DIR = BASE_DIR / "assets"
ANIMATION_DIR = ASSET_DIR / "animations"
SAVE_FILE = BASE_DIR / "data" / "savegame.json"
FONT_FILE = ASSET_DIR / "fonts" / "Jersey10-Regular.ttf"

# Lebenswerte
DAILY_POINTS= 10
WEEKLY_POINTS = 30

# Tasks
DAILY_TASKS = [
    "Kochen", "Staubsaugen", "Zimmer aufräumen",
    "Müll wegbringen", "Bier trinken"
]
WEEKLY_TASKS = ["Bad putzen", "Boden putzen", "Klo putzen", "Küche putzen"]