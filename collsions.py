import pygame
pygame.init()
screen=pygame.display.set_mode((400,600))
pygame.display.set_caption("Collison")
white=(255,255,255)
green=(0,225,0)
red=(225,0,0)
player=pygame.Rect(60,60,60,60)
gold=pygame.Rect(300,200,60,60)
run=True
p_visibilty=True
speed=5
g_visibilty=True
while run:
    pygame.time.delay(30)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    is1=pygame.key.get_pressed()
    if is1[pygame.K_LEFT]or is1[pygame.K_a]:
        player.x-=speed
    if is1[pygame.K_RIGHT]or is1[pygame.K_d]:
        player.x+=speed
    if is1[pygame.K_UP]or is1[pygame.K_w]:
        player.y-=speed
    if is1[pygame.K_DOWN]or is1[pygame.K_s]:
        player.y+=speed
    if player.colliderect(gold):
        g_visibilty=False
    screen.fill(white)
    if p_visibilty:
        pygame.draw.rect(screen,green,player)
    if g_visibilty:
        pygame.draw.rect(screen,red,gold)

    pygame.display.flip()


