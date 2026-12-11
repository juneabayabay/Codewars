
import pygame
import math
import random
import sys

# ==========================================
# COSMIC JOURNEY - 20 SECOND ANIMATION
# ==========================================

pygame.init()

WIDTH = 1280
HEIGHT = 720
FPS = 30
DURATION = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("COSMIC JOURNEY - Solar System")

clock = pygame.time.Clock()

random.seed(15)

# Fonts
title_font = pygame.font.SysFont("Arial", 42, bold=True)
label_font = pygame.font.SysFont("Arial", 19)
timer_font = pygame.font.SysFont("Arial", 18)

BLACK = (5, 8, 25)
WHITE = (255, 255, 255)
GOLD = (255, 190, 75)


# ==========================================
# CREATE PLANET TEXTURES
# ==========================================

def create_planet(size, planet_type):

    surface = pygame.Surface(
        (size, size),
        pygame.SRCALPHA
    )

    center = size / 2
    radius = size / 2

    for y in range(size):
        for x in range(size):

            dx = (x - center) / radius
            dy = (y - center) / radius

            distance = dx * dx + dy * dy

            if distance > 1:
                continue

            light = math.sqrt(1 - distance)
            shade = max(0.18, 0.35 + 0.75 * light)

            if planet_type == "earth":

                pattern = (
                    math.sin(x * 0.035)
                    + math.sin(y * 0.047)
                    + math.sin((x + y) * 0.021)
                    + math.cos(x * 0.017 + y * 0.03)
                )

                if pattern > 0.75:
                    base = (55, 155, 75)
                elif pattern > 0.35:
                    base = (35, 110, 65)
                else:
                    base = (25, 100, 205)

            else:

                pattern = (
                    math.sin(x * 0.06)
                    + math.cos(y * 0.045)
                    + math.sin((x + y) * 0.03)
                )

                if pattern > 0.7:
                    base = (210, 100, 55)
                else:
                    base = (165, 65, 40)

            color = tuple(
                min(255, int(channel * shade))
                for channel in base
            )

            surface.set_at(
                (x, y),
                (*color, 255)
            )

    # Add Mars craters
    if planet_type == "mars":

        for i in range(30):

            cx = random.randint(40, size - 40)
            cy = random.randint(40, size - 40)
            r = random.randint(4, 13)

            pygame.draw.circle(
                surface,
                (110, 48, 35, 180),
                (cx, cy),
                r
            )

            pygame.draw.circle(
                surface,
                (225, 130, 85, 180),
                (cx - 2, cy - 2),
                max(2, r - 3),
                2
            )

    return surface


# Generate textures only once
earth_texture = create_planet(300, "earth")
mars_texture = create_planet(210, "mars")


# ==========================================
# CREATE STARS
# ==========================================

stars = []

for i in range(180):

    stars.append({
        "x": random.randint(0, WIDTH),
        "y": random.randint(0, HEIGHT),
        "size": random.randint(1, 3),
        "brightness": random.randint(100, 255),
        "speed": random.uniform(0.5, 2.0)
    })


def draw_stars(t):

    for star in stars:

        brightness = int(
            star["brightness"]
            * (0.65 + 0.35 * math.sin(t * star["speed"]))
        )

        pygame.draw.circle(
            screen,
            (brightness, brightness, brightness),
            (star["x"], star["y"]),
            star["size"]
        )


# ==========================================
# DRAW GLOWING SUN
# ==========================================

def draw_sun(x, y):

    glow = pygame.Surface(
        (250, 250),
        pygame.SRCALPHA
    )

    pygame.draw.circle(
        glow, (255, 160, 40, 20), (125, 125), 100
    )

    pygame.draw.circle(
        glow, (255, 160, 40, 35), (125, 125), 75
    )

    pygame.draw.circle(
        glow, (255, 160, 40, 60), (125, 125), 50
    )

    screen.blit(
        glow,
        (int(x) - 125, int(y) - 125)
    )

    pygame.draw.circle(
        screen,
        (255, 195, 70),
        (int(x), int(y)),
        35
    )

    pygame.draw.circle(
        screen,
        (255, 230, 150),
        (int(x) - 8, int(y) - 8),
        17
    )


# ==========================================
# DRAW COMPLETION SCREEN
# ==========================================

def draw_completion_screen():

    screen.fill(BLACK)

    draw_stars(DURATION)

    message = title_font.render(
        "COSMIC JOURNEY COMPLETED!",
        True,
        GOLD
    )

    screen.blit(
        message,
        (
            WIDTH // 2 - message.get_width() // 2,
            HEIGHT // 2 - 30
        )
    )

    subtitle = label_font.render(
        "Thank you for exploring our solar system.",
        True,
        WHITE
    )

    screen.blit(
        subtitle,
        (
            WIDTH // 2 - subtitle.get_width() // 2,
            HEIGHT // 2 + 35
        )
    )

    instruction = label_font.render(
        "Close this window to exit.",
        True,
        (170, 190, 220)
    )

    screen.blit(
        instruction,
        (
            WIDTH // 2 - instruction.get_width() // 2,
            HEIGHT // 2 + 75
        )
    )

    pygame.display.flip()


# ==========================================
# MAIN ANIMATION LOOP
# ==========================================

running = True

start_time = pygame.time.get_ticks()

while running:

    clock.tick(FPS)

    elapsed = (
        pygame.time.get_ticks() - start_time
    ) / 1000

    if elapsed >= DURATION:
        break

    t = elapsed

    # Check events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    if not running:
        break

    # Background
    screen.fill(BLACK)

    # Draw stars
    draw_stars(t)

    # Orbit paths
    pygame.draw.ellipse(
        screen,
        (35, 55, 95),
        (180, 180, 920, 390),
        2
    )

    pygame.draw.ellipse(
        screen,
        (45, 40, 80),
        (290, 230, 700, 290),
        1
    )

    # Draw sun
    sun_x = 640
    sun_y = 350

    draw_sun(sun_x, sun_y)

    # ======================================
    # EARTH MOVEMENT AND ROTATION
    # ======================================

    earth_angle = t * 0.7

    earth_x = (
        640 + math.cos(earth_angle) * 330
    )

    earth_y = (
        350 + math.sin(earth_angle) * 150
    )

    earth_rotation = pygame.transform.rotate(
        earth_texture,
        -t * 30
    )

    earth_rect = earth_rotation.get_rect(
        center=(int(earth_x), int(earth_y))
    )

    screen.blit(
        earth_rotation,
        earth_rect
    )

    # Earth label
    earth_label = label_font.render(
        "EARTH",
        True,
        (130, 210, 255)
    )

    screen.blit(
        earth_label,
        (int(earth_x) - 35, int(earth_y) + 155)
    )

    # ======================================
    # MARS MOVEMENT AND ROTATION
    # ======================================

    mars_angle = t * 0.48 + 2

    mars_x = (
        640 + math.cos(mars_angle) * 220
    )

    mars_y = (
        350 + math.sin(mars_angle) * 100
    )

    mars_rotation = pygame.transform.rotate(
        mars_texture,
        t * 45
    )

    mars_rect = mars_rotation.get_rect(
        center=(int(mars_x), int(mars_y))
    )

    screen.blit(
        mars_rotation,
        mars_rect
    )

    # Mars label
    mars_label = label_font.render(
        "MARS",
        True,
        (255, 150, 110)
    )

    screen.blit(
        mars_label,
        (int(mars_x) - 30, int(mars_y) + 115)
    )

    # ======================================
    # TITLE
    # ======================================

    title = title_font.render(
        "COSMIC JOURNEY",
        True,
        WHITE
    )

    screen.blit(
        title,
        (
            WIDTH // 2 - title.get_width() // 2,
            35
        )
    )

    subtitle = label_font.render(
        "An Animated Solar System",
        True,
        GOLD
    )

    screen.blit(
        subtitle,
        (
            WIDTH // 2 - subtitle.get_width() // 2,
            85
        )
    )

    # ======================================
    # TIMER
    # ======================================

    timer_text = timer_font.render(
        f"ANIMATION: {int(t):02d} / 20 SECONDS",
        True,
        (180, 190, 220)
    )

    screen.blit(
        timer_text,
        (30, HEIGHT - 40)
    )

    pygame.display.flip()


# ==========================================
# KEEP WINDOW OPEN AFTER ANIMATION
# ==========================================

if running:

    draw_completion_screen()

    waiting = True

    while waiting:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                waiting = False

        clock.tick(FPS)


# ==========================================
# EXIT PROGRAM
# ==========================================

pygame.quit()
sys.exit()
