import sys
import random
import pygame

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Setup Game Window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")
clock = pygame.time.Clock()

# --- SPRITE CLASSES ---

class Pet(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Try loading an image, otherwise use a placeholder rectangle
        try:
            self.image = pygame.image.load("pet.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (60, 60))
        except FileNotFoundError:
            self.image = pygame.Surface((60, 60), pygame.SRCALPHA)
            pygame.draw.circle(self.image, (0, 150, 255), (30, 30), 30) # Blue circle pet
            
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.speed = 5

    def update(self):
        # Handle continuous movement via key holding
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed

        # Keep the pet inside screen boundaries
        self.rect.clamp_ip(screen.get_rect())


class Food(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        try:
            self.image = pygame.image.load("food.png").convert_alpha()
            self.image = pygame.transform.scale(self.image, (30, 30))
        except FileNotFoundError:
            self.image = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.circle(self.image, (255, 69, 0), (15, 15), 12) # Red-orange food treat
            
        self.rect = self.image.get_rect()
        # Spawn food randomly on the screen with a margin
        self.rect.x = random.randint(50, SCREEN_WIDTH - 50)
        self.rect.y = random.randint(50, SCREEN_HEIGHT - 50)

# --- GAME SETUP ---

# Load Background
try:
    background = pygame.image.load("background.png").convert()
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))
except FileNotFoundError:
    # Fallback to a solid dark green grass background if no file exists
    background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background.fill((34, 139, 34))

# Create Sprite Groups
all_sprites = pygame.sprite.Group()
food_group = pygame.sprite.Group()

# Instantiate Pet
pet = Pet()
all_sprites.add(pet)

# Instantiate Food Items (e.g., 10 treats)
for _ in range(10):
    food_item = Food()
    all_sprites.add(food_item)
    food_group.add(food_item)

# Font setup for completion message
named_font = pygame.font.SysFont("arial", 48, bold=True)
game_over = False

# --- MAIN GAME LOOP ---
running = True
while running:
    # 1. Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update Game Logic
    if not game_over:
        all_sprites.update()

        # Collision Detection: True argument automatically removes hit food from group
        pygame.sprite.spritecollide(pet, food_group, dokill=True)

        # Check Win Condition
        if len(food_group) == 0:
            game_over = True

    # 3. Draw & Render
    # Draw background first
    screen.blit(background, (0, 0))
    
    # Draw all active sprites
    all_sprites.draw(screen)

    # Show Completion Message if all items are collected
    if game_over:
        text_surface = named_font.render("Game Complete!", True, (255, 255, 255))
        text_rect = text_surface.get_rect()
        # Center the text strictly in the middle of the screen
        text_rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
        # Optional: draw a semi-transparent box behind text for readability
        overlay = pygame.Surface((text_rect.width + 40, text_rect.height + 20))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(180)
        overlay_rect = overlay.get_rect(center=text_rect.center)
        screen.blit(overlay, overlay_rect)
        
        screen.blit(text_surface, text_rect)

    # Refresh the display
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()