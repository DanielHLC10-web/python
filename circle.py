import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))

done=True
while done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    pygame.draw.circle(screen,(100,0,40),(450,60),60,20)
    pygame.draw.circle(screen,"#FFD700",(60,60),60)
    pygame.display.flip()