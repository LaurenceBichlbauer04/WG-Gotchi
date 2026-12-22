import pygame
from config import WIDTH, HEIGHT, EMULATOR, SCALE


class Display:

    def __init__(self):
        self.surface = pygame.Surface((WIDTH, HEIGHT))

        if EMULATOR:
            self.window = pygame.display.set_mode(
                (WIDTH * SCALE, HEIGHT * SCALE)
            )
        else:
            self.window = pygame.display.set_mode(
                (WIDTH, HEIGHT), pygame.FULLSCREEN
            )

        pygame.display.set_caption("Gorlock the Destroyer")

    def update(self):

        if self.surface.get_size() != self.window.get_size():

            scaled = pygame.transform.scale(
                self.surface, self.window.get_size()
            )

            self.window.blit(scaled, (0, 0))

        else:

            self.window.blit(self.surface, (0, 0))

        pygame.display.flip()

    def touch_position(self, pos):
        width, height = self.window.get_size()

        return (
            int(pos[0] * WIDTH / width),
            int(pos[1] * HEIGHT / height)
        )