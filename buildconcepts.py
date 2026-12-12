import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))

done=True
while done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    pygame.draw.rect(screen,(0,225,0),pygame.Rect(30,30,40,100))
    pygame.draw.rect(screen,(225,0,0),pygame.Rect(200,30,40,80))

    pygame.display.flip()