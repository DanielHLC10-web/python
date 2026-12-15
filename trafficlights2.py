# Smart Traffic Signal Simulator

# Step 1: Import and Initialize Pygame
import pygame
import random

pygame.init()

# Step 2: Create the Custom Event IDs
CAR_COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
SIGNAL_CHANGE_EVENT = pygame.USEREVENT + 2

# Step 3: Define the Colours
ROAD = pygame.Color("darkgray")
WHITE = pygame.Color("white")
YELLOW = pygame.Color("yellow")
BLUE = pygame.Color("blue")
ORANGE = pygame.Color("orange")
RED = pygame.Color("red")
GREEN = pygame.Color("green")
BLACK = pygame.Color("black")
WINDOW_BLUE = pygame.Color("lightblue")

# Traffic light line position on the road
SIGNAL_X = 300


# Step 4 & Step 5: Create the Car Sprite Class with Image, Rect, and Velocity
class Car(pygame.sprite.Sprite):

    def __init__(self, color, width, height, velocity):
        super().__init__()

        self.width = width
        self.height = height
        self.color = color
        self.velocity= velocity

        # Create a transparent surface with SRCALPHA so corners outside the car stay see-through
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self.draw_car()

        # Store position with get_rect()
        self.rect = self.image.get_rect()

        # Set horizontal velocity
        velocity = [3,0]

    def draw_car(self):
        # Clear the surface to transparent before drawing
        self.image.fill((0, 0, 0, 0))

        # Wheels (top and bottom)
        pygame.draw.rect(self.image, BLACK, (10, 0, 12, 5))
        pygame.draw.rect(self.image, BLACK, (self.width - 22, 0, 12, 5))
        pygame.draw.rect(self.image, BLACK, (10, self.height - 5, 12, 5))
        pygame.draw.rect(self.image, BLACK, (self.width - 22, self.height - 5, 12, 5))

        # Main car body
        pygame.draw.rect(self.image, self.color, (2, 5, self.width - 4, self.height - 10), border_radius=8)

        # Car cabin and windows
        pygame.draw.rect(self.image, BLACK, (16, 9, self.width - 32, self.height - 18), border_radius=5)
        pygame.draw.rect(self.image, WINDOW_BLUE, (20, 11, self.width - 40, self.height - 22), border_radius=3)

        # Headlights at the front
        if self.velocity[0] >= 0:
            pygame.draw.circle(self.image, YELLOW, (self.width - 4, 11), 3)
            pygame.draw.circle(self.image, YELLOW, (self.width - 4, self.height - 11), 3)
        else:
            pygame.draw.circle(self.image, YELLOW, (4, 11), 3)
            pygame.draw.circle(self.image, YELLOW, (4, self.height - 11), 3)

    # Step 6 & Step 7: Move the Car, Check Light/Boundaries, and Post Custom Events
    def update(self):
        # Moving right toward SIGNAL_X on RED
        if (
            signal_color == RED
            and self.velocity[0] > 0
            and self.rect.right < SIGNAL_X
            and self.rect.right + self.velocity[0] >= SIGNAL_X
        ):
            self.rect.right = SIGNAL_X

        # Moving left toward SIGNAL_X on RED
        elif (
            signal_color == RED
            and self.velocity[0] < 0
            and self.rect.left > SIGNAL_X
            and self.rect.left + self.velocity[0] <= SIGNAL_X
        ):
            self.rect.left = SIGNAL_X

        # Green light (or not about to cross SIGNAL_X on red): move normally
        else:
            self.rect.move_ip(self.velocity)

        sensor_triggered = False

        # Reverse direction when hitting left or right edge
        if self.rect.left <= 0 or self.rect.right >= 600:
            self.velocity[0] = -self.velocity[0]
            self.draw_car()
            sensor_triggered = True

        # Post custom events when boundary sensor is triggered
        if sensor_triggered:
            pygame.event.post(pygame.event.Event(CAR_COLOR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(SIGNAL_CHANGE_EVENT))

    def change_color(self):
        self.color = random.choice([WHITE, YELLOW, BLUE, ORANGE])
        self.draw_car()


def change_signal():
    global signal_color
    if signal_color == RED:
        signal_color = GREEN
    else:
        signal_color = RED


# Step 8: Create and Use the Sprite Group
all_sprites = pygame.sprite.Group()

car = Car(WHITE, 70, 35,[3,0])
car.rect.x = 50
car.rect.y = 300
all_sprites.add(car)

# Create the game window
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Smart Traffic Signal Simulator")

signal_color = RED
clock = pygame.time.Clock()
running = True

# Step 9 & Step 10: Game Loop, Custom Events, and Drawing
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CAR_COLOR_CHANGE_EVENT:
            car.change_color()
        elif event.type == SIGNAL_CHANGE_EVENT:
            change_signal()

    # Update sprite group
    all_sprites.update()

    # Draw road background
    screen.fill(ROAD)

    # Draw stop line at the traffic signal
    pygame.draw.line(screen, WHITE, (SIGNAL_X, 275), (SIGNAL_X, 375), 3)

    # Draw road divider lines
    for x in range(0, 600, 80):
        pygame.draw.rect(screen, WHITE, (x, 345, 45, 5))

    # Draw traffic-signal box and light
    pygame.draw.rect(screen, BLACK, (275, 40, 50, 90))
    pygame.draw.circle(screen, signal_color, (300, 85), 20)

    # Draw all sprites
    all_sprites.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()