import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption("doggie")
c=pygame.image.load("doggie.jpg").convert_alpha()
c=pygame.transform.scale(c,(150,150))
while not False:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    screen.fill((0,255,0))
    screen.blit(c,(180,180))
    pygame.display.flip()