import math
import random
import pygame

# Portrait dimensions (width < height)
src_wdth = 450
src_hght = 800

psy = src_hght - 110
psx = (src_wdth - 64) // 2
base_esx = 2
esy = 24
got = psy - 20
collision = 32
base_bullet_speed = 10
base_player_speed = 5

pygame.init()
screen = pygame.display.set_mode((src_wdth, src_hght))
pygame.display.set_caption("Space invader")
icon = pygame.image.load("ufo.png")
pygame.display.set_icon(icon)
player = pygame.image.load("player.png")
life_icon = pygame.transform.smoothscale(player, (24, 24))
bullet = pygame.image.load("bullet.png")
bg_raw = pygame.image.load("background.png")
bg = pygame.transform.smoothscale(bg_raw, (src_wdth, src_hght))
enemy = pygame.image.load("enemy.png")

font = pygame.font.Font("val.ttf", 28)
overfont = pygame.font.Font("val.ttf", 44)


def make_wave(current_level):
    speed = base_esx * (1 + (current_level - 1) * 0.15)
    return [
        {
            "x": random.randint(0, src_wdth - 64),
            "y": random.randint(80, 260),
            "dx": speed if random.choice([True, False]) else -speed,
            "alive": True,
        }
        for _ in range(6)
    ]


score = 0
level = 1
lives = 3
en = make_wave(level)

bullet_x = 0
bullet_y = psy
bullet_state = "ready"

px, py = psx, psy
move_dir = 0  # -1 left, 0 still, 1 right


def current_player_speed():
    return base_player_speed * (1 + (level - 1) / 10)


def current_bullet_speed():
    return min(base_bullet_speed + (level - 1), 20)


def show_hud():
    score_surf = font.render(f"Score: {score}", True, (255, 255, 255))
    level_surf = font.render(f"LEVEL {level}", True, (255, 255, 0))
    screen.blit(score_surf, (10, 10))
    screen.blit(level_surf, (10, 44))

    for k in range(lives):
        screen.blit(life_icon, (src_wdth - 34 - k * 30, 12))


def over():
    over_surf = overfont.render("Game Over!", True, (255, 0, 0))
    rect = over_surf.get_rect(center=(src_wdth // 2, src_hght // 2))
    screen.blit(over_surf, rect)


def dp():
    screen.blit(player, (px, py))


def ep(en_data):
    screen.blit(enemy, (en_data["x"], en_data["y"]))


def bull():
    screen.blit(bullet, (bullet_x + 10, bullet_y + 16))


def col_detect(enemy_data):
    bx = bullet_x + 10
    by = bullet_y + 16
    return math.hypot(enemy_data["x"] - bx, enemy_data["y"] - by) < collision


running = True
clock = pygame.time.Clock()

while running:
    screen.blit(bg, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                move_dir = -1
            if event.key in (pygame.K_RIGHT, pygame.K_d):
                move_dir = 1
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bullet_x = px + 16
                bullet_y = py
                bullet_state = "fire"

        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_a, pygame.K_d):
                keys = pygame.key.get_pressed()
                if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                    move_dir = -1
                elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                    move_dir = 1
                else:
                    move_dir = 0

    px_c = move_dir * current_player_speed()
    px = max(0, min(px + px_c, src_wdth - 64))

    wave_breached = False
    for i in en:
        if not i["alive"]:
            continue

        if i["y"] >= got:
            lives -= 1
            wave_breached = True
            break

        i["x"] += i["dx"]

        if i["x"] <= 0:
            i["x"] = 0
            i["dx"] = abs(i["dx"])
            i["y"] += esy
        elif i["x"] >= src_wdth - 64:
            i["x"] = src_wdth - 64
            i["dx"] = -abs(i["dx"])
            i["y"] += esy

        if bullet_state == "fire" and col_detect(i):
            bullet_y = psy
            bullet_state = "ready"
            score += 1
            i["alive"] = False
            continue

        ep(i)

    if wave_breached:
        bullet_state = "ready"
        bullet_y = psy
        if lives <= 0:
            for e in en:
                e["y"] = 2000
            show_hud()
            over()
            pygame.display.update()
            pygame.time.wait(2000)
            running = False
        else:
            # Redo the same wave at the current level
            en = make_wave(level)
    elif all(not e["alive"] for e in en):
        # Clear all 6 enemies to advance to the next level
        level += 1
        en = make_wave(level)

    if bullet_state == "fire":
        bull()
        bullet_y -= current_bullet_speed()
        if bullet_y <= 0:
            bullet_state = "ready"
            bullet_y = psy

    show_hud()
    dp()

    pygame.display.update()
    clock.tick(60)

pygame.quit()