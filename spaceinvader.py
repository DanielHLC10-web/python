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

font=pygame.font.Font("val.ttf",32)
overfont=pygame.font.Font("val.ttf",48)

en=[{
    "x":random.randint(0,src_wdth-64),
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
def ep(en):
    screen.blit(enemy,(en['x'],en['y']))
def bull():
    screen.blit(bullet,(bullet_x+10,bullet_y+16))
def col_detect(enemy):
    return math.hypot(enemy["x"]-bullet_x,enemy["y"])<collision
running=True
clock=pygame.time.Clock()

while running:
    screen.blit(bg, (0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False

        if event.type ==pygame.KEYDOWN:
            if event.key ==pygame.K_LEFT or event.key==pygame.K_a:
                px_c =-5

            if event.key == pygame.K_RIGHT or event.key==pygame.K_d:
                px_c=5

            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bullet_x=px+16
                bullet_y=py
                bullet_state="fire"

        if event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT,pygame.K_RIGHT]:
                px_c=0



    px = max(0,min(px + px_c, src_wdth-64))

    for i in en:
        if i["y"] >=got:
            for e in en:
                e["y"]=2000

            over()
            pygame.display.update()
            pygame.time.wait(2000)
            running-False
            break

        i["x"]+=i["dx"]

        if i["x"]<= 0 or i["x"]>=src_wdth-64:
            i["dx"]*=-1
            i["y"]+= esy
        if bullet_state=="fire" and col_detect(i):
            bullet_y=psy
            bullet_state="ready"
            score +=1
            i["x"]-random.randint(0, src_wdth-64)
            i["y"]=random.randint(50,150)

        ep(i)


    if bullet_state=="fire":
        bull()
        bullet_y-=bullet_speed
        if bullet_y <=0:
            bullet_state="ready"
            bullet_y=psy


    showscore()
    dp()

    pygame.display.update()
    clock.tick(60)


pygame.quit()

        

            





    






        



