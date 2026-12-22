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


class Animation:

    def __init__(self, frames, durations, loop=True):
        self.frames = frames
        self.durations = durations
        self.loop = loop

        self.frame_index = 0
        self.elapsed_time = 0
        self.finished = False

    def update(self, dt):
        if self.finished == True:
            return

        self.elapsed_time += dt

        while self.elapsed_time >= self.durations[self.frame_index]:
            self.elapsed_time -= self.durations[self.frame_index]
            self.frame_index += 1

            if self.frame_index == len(self.frames):
                if self.loop == True:
                    self.frame_index = 0
                else:
                    self.frame_index = len(self.frames) - 1
                    self.finished = True
                    return

        

    def get_frame(self):
        return self.frames[self.frame_index]

    def reset(self):
        self.frame_index = 0
        self.elapsed_time = 0
        self.finished = False



class AnimationManager:

    def __init__(self, default_animation="idle_healthy"):
        self.animations = {}
        self.current_animation = None
        self.default_animation = default_animation

    def add_animation(self, name, loop = True):
        frames, durations = load_spritesheet(name)
        self.animations[name] = Animation(frames, durations, loop)

    def play(self, name):
        if name not in self.animations:
            return
        if self.current_animation == name:
            return
        
        self.current_animation = name
        self.animations[name].reset()

    def update(self, dt):
        if self.current_animation is None:
            return

        animation = self.animations[self.current_animation]

        animation.update(dt)

        if animation.finished:
            self.play(self.default_animation)

    def get_frame(self):
        if self.current_animation is None:
            return None
        
        return self.animations[self.current_animation].get_frame()
        
