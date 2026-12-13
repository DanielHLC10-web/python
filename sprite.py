import pygame,random
pygame.init()
screen=pygame.display.set_mode((500,500))
def charmeleon():
    return random.choices(range(256),k=3)
done=True
while done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()

    pygame.draw.rect(screen,charmeleon(),pygame.Rect(30,30,40,100))
    pygame.draw.rect(screen,charmeleon(),pygame.Rect(200,30,40,100))
    pygame.draw.circle(screen,charmeleon(),(400,300),60,20)
    pygame.draw.circle(screen,charmeleon(),(300,150),60)

    pygame.display.flip()