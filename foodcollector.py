import pygame

pygame.init()

SCREEN_W = 1280
SCREEN_H = 720
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Collision")
clock = pygame.time.Clock()


raw_garfield = pygame.image.load("Garfield.webp").convert()
raw_garfield.set_colorkey((255, 255, 255))
garfield_img = pygame.transform.smoothscale(raw_garfield, (150, 150))


bg_img = pygame.transform.scale(
    pygame.image.load("bg.jpg").convert(), (SCREEN_W, SCREEN_H)
)

# 3. Load Food, remove white background (Option 1), and keep it small
raw_lasagna = pygame.image.load(
    r"c:\Users\Danie\OneDrive\Pictures\Screenshots\Screenshot 2026-12-16 121354.png"
).convert()
raw_lasagna.set_colorkey((255, 255, 255))
lasagna_img = pygame.transform.smoothscale(raw_lasagna, (60, 40))

# Rects for position & collision
pet = garfield_img.get_rect(topleft=(100, 100))
food = lasagna_img.get_rect(topleft=(600, 350))
got_food_img=pygame.image.load("gotfood.jpg")
get_food_img=pygame.transform.scale(got_food_img,(60,40))


font = pygame.font.Font("val.ttf", 36, )

popup_icon=get_food_img
def reset_game():
  global f_visibility, got_food
  pet.topleft = (100, 100)
  f_visibility = True
  got_food = False


run = True
p_visibility = True
f_visibility = True
got_food = False
speed = 5

while run:
  clock.tick(60)

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      run = False
    if event.type == pygame.KEYDOWN and got_food:
      if event.key in (pygame.K_r, pygame.K_SPACE):
        reset_game()

  # Movement controls
  keys = pygame.key.get_pressed()
  if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    pet.x -= speed
  if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
    pet.x += speed
  if keys[pygame.K_UP] or keys[pygame.K_w]:
    pet.y -= speed
  if keys[pygame.K_DOWN] or keys[pygame.K_s]:
    pet.y += speed

  # Check collision with food
  if f_visibility and pet.colliderect(food):
    f_visibility = False
    got_food = True

  # Draw background, sprites, and popup
  screen.blit(bg_img, (0, 0))
  if p_visibility:
    screen.blit(garfield_img, pet)
  if f_visibility:
    screen.blit(lasagna_img, food)

  if got_food:
    popup_rect = pygame.Rect(0, 0, 520, 110)
    popup_rect.center = (SCREEN_W // 2, SCREEN_H // 2)
    
    pygame.draw.rect(screen, (255, 250, 220), popup_rect, border_radius=12)
    pygame.draw.rect(screen, (40, 40, 40), popup_rect, 3, border_radius=12)
    
      # Picture on the left side of the popup
    icon_rect = popup_icon.get_rect(
     midleft=(popup_rect.left + 20, popup_rect.centery)
      )
    screen.blit(popup_icon, icon_rect)
    
      # Text to the right of the picture
    msg = font.render("Garfield got the food!", True, (20, 20, 20))
    msg_rect = msg.get_rect(
    midleft=(icon_rect.right + 16, popup_rect.centery)
      )
    screen.blit(msg, msg_rect)
  pygame.display.flip()
   
  
  
