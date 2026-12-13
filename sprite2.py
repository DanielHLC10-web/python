import pygame,random
pygame.init()
SPRITE_EVENT= pygame.USEREVENT + 1
BG_EVENT= pygame.USEREVENT + 2
bg_colors=['blue','lightblue','darkblue']
sprite_colors=['yellow','magenta','orange','white']

class Sprite(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30,20))
        self.image.fill('white')
        self.rect=self.image.get_rect()
        self.rect.x= random.randint(0,500)
        self.rect.y= random.randint(0,400)
        self.speed=[2,2]

    def update(self):
        self.rect.move_ip(self.speed)

        if self.rect.left <=0 or self.rect.right >= 500:
            self.speed[0] *=-1
            pygame.event.post(pygame.event.Event(SPRITE_EVENT))
            pygame.event.post(pygame.event.Event(BG_EVENT))


        if self.rect.top <=0 or self.rect.bottom >= 400:
            self.speed[1] *=-1
            pygame.event.post(pygame.event.Event(SPRITE_EVENT))
            pygame.event.post(pygame.event.Event(BG_EVENT))

    def change_color(self):
        self.image.fill(random.choice(sprite_colors))


sprites=pygame.sprite.Group(Sprite())
screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")
bg_color='blue'
clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()

        elif event.type == SPRITE_EVENT:
            sprites.sprites()[0].change_color()

    
        elif event.type == BG_EVENT:
            bg_color = random.choice(bg_colors)


    sprites.update()
    screen.fill(bg_color)
    sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)