
import pygame
 

pygame.init()
 

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
 
display_surface = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)
 
pygame.display.set_caption(
    "Wildlife Information Display"
)
 

background_image = pygame.transform.scale(
    pygame.image.load("stripes.jpg").convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)
 

wildlife_image = pygame.transform.scale(
    pygame.image.load("tiger.webp").convert_alpha(),
    (220, 220)
)
 

wildlife_rect = wildlife_image.get_rect(
    center=(
        SCREEN_WIDTH // 2,
        SCREEN_HEIGHT // 2 - 30
    )
)
 

heading_font = pygame.font.Font("val.ttf", 42)
fact_font = pygame.font.Font("val.ttf", 28)
 

heading_text = heading_font.render(
    "King of the Jungle: Tiger",
    True,
    pygame.Color("white")
)
 
heading_rect = heading_text.get_rect(
    center=(SCREEN_WIDTH // 2, 45)
)
 

fact_text = fact_font.render(
    "Tigers are powerful wild cats.",
    True,
    pygame.Color("white")
)
 
fact_rect = fact_text.get_rect(
    center=(SCREEN_WIDTH // 2, 420)
)
 
 

def game_loop():
    # Create a clock to control the frame rate
    clock = pygame.time.Clock()
 
    running = True
 
    while running:
        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
 
        # Draw the background
        display_surface.blit(
            background_image,
            (0, 0)
        )
 
        # Draw the wildlife image
        display_surface.blit(
            wildlife_image,
            wildlife_rect
        )
 
        # Display the heading and fact
        display_surface.blit(
            heading_text,
            heading_rect
        )
 
        display_surface.blit(
            fact_text,
            fact_rect
        )
 
        # Update the screen
        pygame.display.flip()
 
        # Limit the game to 30 frames per second
        clock.tick(30)
 
    # Close Pygame
    pygame.quit()
 
 
# Run the application
if __name__ == "__main__":
    game_loop()
