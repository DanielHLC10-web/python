import pygame,math,random

psy=220
psx=370
src_wdth=800
src_hght=400
esx=2
esy=20
got=psy-20
collision=28
bullet_speed=10
pygame.init()
screen=pygame.display.set_mode((src_wdth,src_hght))
pygame.display.set_caption("Space invader")
icon=pygame.image.load('ufo.png')
pygame.display.set_icon(icon)
player=pygame.image.load('player.png')
bullet=pygame.image.load('bullet.png')
bg=pygame.image.load('background.png')
enemy=pygame.image.load('enemy.png')

font=pygame.font.Font("spaceship.zip",32)
overfont=pygame.font.Font("spaceship.zip",48)

enemy=[{
    "x":random.randint((0,src_wdth-64)),
    "y":random.randint(50,150),
    "dx":esx

}for _ in range(6)]

bullet_x=0
bullet_y=psy
bullet_state="ready"

px,py=psx,psy
px_c=0

score=0


def showscore():
    score1=font.render(f"Score:{score}",True,(225,225,225))
    screen.blit(score1,(10,10))
def over():
    over1=overfont.render("Game Over!",True,(255,0,0))
    screen.blit(over1,(200,250))
def dp():
    screen.blit(player,(px,py))
def ep(enemy):
    screen.blit(enemy,(enemy['x'],enemy['y']))
def bull():
    screen.blit(bullet,(bullet_x+10,bullet_y+16))
def col_detect(enemy):
    return math.hypot(enemy["x"]-bullet_x,enemy["y"])<collision



