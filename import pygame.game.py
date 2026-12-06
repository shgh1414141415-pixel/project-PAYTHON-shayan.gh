import pygame
import random
import sys

# --- راه‌اندازی ---
pygame.init()
WIDTH, HEIGHT = 480, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Dodge Game")
clock = pygame.time.Clock()

# --- رنگ‌ها ---
WHITE = (245, 245, 245)
BLUE  = (50, 120, 220)
RED   = (220, 60, 60)
BLACK = (30, 30, 30)

# --- بازیکن ---
player_w, player_h = 60, 60
player_x = WIDTH // 2 - player_w // 2
player_y = HEIGHT - 80
player_speed = 6

# --- شیء افتان ---
obj_w, obj_h = 40, 40
obj_x = random.randint(0, WIDTH - obj_w)
obj_y = -obj_h
obj_speed = 5

font = pygame.font.SysFont("Arial", 24, bold=True)
score = 0
game_over = False
running = True

# --- حلقه اصلی بازی ---
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:          # شروع دوباره
                player_x = WIDTH // 2 - player_w // 2
                obj_x = random.randint(0, WIDTH - obj_w)
                obj_y = -obj_h
                score = 0
                game_over = False

    if not game_over:
        # حرکت بازیکن
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        player_x = max(0, min(WIDTH - player_w, player_x))

        # حرکت شیء
        obj_y += obj_speed
        if obj_y > HEIGHT:
            obj_y = -obj_h
            obj_x = random.randint(0, WIDTH - obj_w)
            score += 1
            obj_speed = min(obj_speed + 0.15, 14)   # سخت‌تر شدن تدریجی

        # برخورد
        p_rect = pygame.Rect(player_x, player_y, player_w, player_h)
        o_rect = pygame.Rect(obj_x, obj_y, obj_w, obj_h)
        if p_rect.colliderect(o_rect):
            game_over = True

    # --- رسم ---
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_w, player_h), border_radius=10)
    pygame.draw.rect(screen, RED,  (obj_x, obj_y, obj_w, obj_h), border_radius=10)

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    if game_over:
        over_text = font.render("Game Over! Press R", True, BLACK)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2))

    pygame.display.flip()

pygame.quit()
sys.exit()