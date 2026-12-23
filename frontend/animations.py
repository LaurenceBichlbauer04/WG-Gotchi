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

    def __init__(self, frames, durations, loop=True, priority = 0, nextAnimation = None):
        self.frames = frames
        self.durations = durations
        self.loop = loop
        self.frame_changed = False

        self.priority = priority
        self.nextAnimation = nextAnimation

        self.frame_index = 0
        self.elapsed_time = 0
        self.finished = False

    def update(self, dt):
        self.frame_changed = False

        if self.finished:
            return

        self.elapsed_time += dt

        while self.elapsed_time >= self.durations[self.frame_index]:
            self.elapsed_time -= self.durations[self.frame_index]
            self.frame_index += 1
            self.frame_changed = True

            if self.frame_index == len(self.frames):
                if self.loop:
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

    def __init__(self, default_animation="idle_healthy", default_blink_animation = "blink_healthy"):
        self.animations = {}
        self.current_animation = None
        self.default_animation = default_animation
        self.default_blink_animation = default_blink_animation

    def add_animation(self, name, loop = True, priority = 0, nextAnimation = None):
        frames, durations = load_spritesheet(name)
        self.animations[name] = Animation(frames, durations, loop, priority, nextAnimation)

    def play(self, name, force = False):
        if name not in self.animations:
            return
        if self.current_animation == name:
            return
        if self.current_animation is not None and not force:
            if self.animations[name].priority <= self.animations[self.current_animation].priority:
                return
        
        self.current_animation = name
        self.animations[name].reset()

    def update(self, dt):
        if self.current_animation is None:
            return

        animation = self.animations[self.current_animation]

        animation.update(dt)

        if animation.finished:

            if animation.nextAnimation is not None:
                self.play(animation.nextAnimation, True)
                
            else: 
                self.play(self.default_animation, True)
            

        


    def get_frame(self):
        if self.current_animation is None:
            return None
        
        return self.animations[self.current_animation].get_frame()
        
