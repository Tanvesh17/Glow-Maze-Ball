import pygame
import sys

# --------------------------------------------------
# INITIAL SETUP
# --------------------------------------------------

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Glow Ball Maze Game")

clock = pygame.time.Clock()
FPS = 60

# --------------------------------------------------
# COLORS
# --------------------------------------------------

DARK_BG = (15, 15, 30)
BALL_COLOR = (0, 255, 255)
WALL_COLOR = (255, 60, 60)
GOAL_COLOR = (0, 255, 120)

# --------------------------------------------------
# BALL SETTINGS
# --------------------------------------------------

BALL_RADIUS = 10
ball_x = 60         
ball_y = 60
BALL_SPEED = 4

# --------------------------------------------------
# MAZE WALLS
# --------------------------------------------------

walls = [
    pygame.Rect(100, 100, 600, 20),
    pygame.Rect(100, 200, 20, 300),
    pygame.Rect(200, 300, 500, 20),
    pygame.Rect(700, 100, 20, 400),
    pygame.Rect(300, 150, 20, 300),
]

# --------------------------------------------------
# GOAL
# --------------------------------------------------

goal = pygame.Rect(740, 520, 40, 40)

# --------------------------------------------------
# GLOW BALL FUNCTION
# --------------------------------------------------

def draw_glow_circle(surface, color, x, y, radius):
    for i in range(8, 0, -1):
        glow_radius = radius + i * 2
        glow_surface = pygame.Surface(
            (glow_radius * 2, glow_radius * 2),
            pygame.SRCALPHA
        )
        pygame.draw.circle(
            glow_surface,
            (*color, 20),
            (glow_radius, glow_radius),
            glow_radius
        )
        surface.blit(
            glow_surface,
            (x - glow_radius, y - glow_radius)
        )

    pygame.draw.circle(surface, color, (x, y), radius)

# --------------------------------------------------
# MAIN LOOP
# --------------------------------------------------

running = True
while running:
    clock.tick(FPS)
    screen.fill(DARK_BG)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Save old position
    old_x, old_y = ball_x, ball_y

    # Movement
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        ball_x -= BALL_SPEED
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        ball_x += BALL_SPEED
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        ball_y -= BALL_SPEED
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        ball_y += BALL_SPEED

    # Keep ball inside screen
    ball_x = max(BALL_RADIUS, min(WIDTH - BALL_RADIUS, ball_x))
    ball_y = max(BALL_RADIUS, min(HEIGHT - BALL_RADIUS, ball_y))

    # Ball collision rect
    ball_rect = pygame.Rect(
        ball_x - BALL_RADIUS,
        ball_y - BALL_RADIUS,
        BALL_RADIUS * 2,
        BALL_RADIUS * 2
    )

    # Wall collision
    for wall in walls:
        if ball_rect.colliderect(wall):
            ball_x, ball_y = old_x, old_y
            break

    # Draw walls
    for wall in walls:
        pygame.draw.rect(screen, WALL_COLOR, wall)

    # Draw goal
    pygame.draw.rect(screen, GOAL_COLOR, goal)

    # Win condition
    if ball_rect.colliderect(goal):
        print("🎉 YOU WIN!")
        running = False

    # Draw ball
    draw_glow_circle(screen, BALL_COLOR, ball_x, ball_y, BALL_RADIUS)

    pygame.display.flip()

pygame.quit()
sys.exit()
