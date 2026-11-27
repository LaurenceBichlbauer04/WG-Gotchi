
import pygame
from config import FPS
from frontend.display import Display

pygame.init()

display = Display()
screen = display.surface
clock = pygame.time.Clock()

font = pygame.font.Font(None, 28)
title_font = pygame.font.Font(None, 36)

# Farben
BACKGROUND = (220, 235, 200)
DARK = (49, 70, 43)
GREEN = (83, 139, 69)
PET_COLOR = (142, 182, 110)
WHITE = (255, 255, 255)

# Buttons
feed_button = pygame.Rect(20, 260, 210, 45)
play_button = pygame.Rect(250, 260, 210, 45)

health = 80
happy = False
running = True


def draw_text(text, font, color, position):
    image = font.render(text, True, color)
    screen.blit(image, position)


def draw_button(rect, text):
    pygame.draw.rect(screen, GREEN, rect, border_radius=10)

    image = font.render(text, True, WHITE)
    screen.blit(image, image.get_rect(center=rect.center))


while running:

    # Touch-Eingaben
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                pos = display.touch_position(event.pos)

                if feed_button.collidepoint(pos):
                    health = min(100, health + 5)
                    happy = True

                if play_button.collidepoint(pos):
                    happy = not happy

    # Hintergrund
    screen.fill(BACKGROUND)

    # Titel und Lebenspunkte
    draw_text("WG-Gochi", title_font, DARK, (20, 15))
    draw_text(f"HP: {health}/100", font, DARK, (340, 20))

    # Lebensbalken
    pygame.draw.rect(
        screen, (180, 198, 165),
        (20, 50, 440, 12), border_radius=6
    )

    pygame.draw.rect(
        screen, GREEN,
        (20, 50, int(440 * health / 100), 12),
        border_radius=6
    )

    # Haustier
    pygame.draw.circle(screen, PET_COLOR, (240, 155), 60)
    pygame.draw.circle(screen, DARK, (240, 155), 60, 3)

    # Augen
    pygame.draw.circle(screen, DARK, (220, 140), 6)
    pygame.draw.circle(screen, DARK, (260, 140), 6)

    # Mund und Stimmung
    if happy:
        pygame.draw.ellipse(screen, DARK, (220, 165, 40, 22))
        message = "Danke!"
    else:
        pygame.draw.line(screen, DARK, (225, 175), (255, 175), 3)
        message = "Hallo WG!"

    image = font.render(message, True, DARK)
    screen.blit(image, image.get_rect(center=(240, 235)))

    # Buttons
    draw_button(feed_button, "Fuettern")
    draw_button(play_button, "Spielen")

    # Display aktualisieren
    display.update()
    clock.tick(FPS)

pygame.quit()
