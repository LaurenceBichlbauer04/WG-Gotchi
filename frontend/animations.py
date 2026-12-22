import pygame
import json

from config import ANIMATION_DIR, SPRITE_SCALE


def load_spritesheet(name):

    image_path = ANIMATION_DIR / f"{name}.png"
    json_path = ANIMATION_DIR / f"{name}.json"

    sheet = pygame.image.load(image_path).convert_alpha()

    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    frames = []
    durations = []

    # JSON Hash und JSON Array unterstützen
    entries = data["frames"]

    if isinstance(entries, dict):
        entries = entries.values()

    for entry in entries:

        frame = entry["frame"]

        rect = pygame.Rect(
            frame["x"],
            frame["y"],
            frame["w"],
            frame["h"]
        )

        image = sheet.subsurface(rect).copy()

        image = pygame.transform.scale(
            image,
            (
                frame["w"] * SPRITE_SCALE,
                frame["h"] * SPRITE_SCALE
            )
        )

        frames.append(image)
        durations.append(entry["duration"])

    return frames, durations