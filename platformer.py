import pygame
import sys
import math
import random

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
GRAVITY = 0.8
JUMP_STRENGTH = -15
PLAYER_SPEED = 5
TILE_SIZE = 32
CHUNK_SIZE = 800  # Width of each chunk for infinite generation
PLATFORM_CLEANUP_DISTANCE = 1000  # Distance to clean up old platforms

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
BROWN = (139, 69, 19)
SKY_BLUE = (135, 206, 235)
PURPLE = (128, 0, 128)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((30, 40))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        
    def update(self):
        # Apply gravity
        self.vel_y += GRAVITY
        
        # Update position
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
        # Check screen boundaries
        if self.rect.left < 0:
            self.rect.left = 0
            self.vel_x = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.vel_x = 0
            
    def jump(self):
        if self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(BROWN)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Python Platformer")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Create sprite groups
        self.all_sprites = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()
        
        # Create player
        self.player = Player(100, 500)
        self.all_sprites.add(self.player)
        
        # Create platforms
        self.create_level()
        
        # Camera
        self.camera_x = 0
        
    def create_level(self):
        # Ground platforms
        for x in range(0, SCREEN_WIDTH * 3, TILE_SIZE):
            platform = Platform(x, SCREEN_HEIGHT - TILE_SIZE, TILE_SIZE, TILE_SIZE)
            self.platforms.add(platform)
            self.all_sprites.add(platform)
            
        # Floating platforms
        platforms_data = [
            (200, 450, 100, 20),
            (400, 350, 100, 20),
            (600, 250, 100, 20),
            (800, 400, 100, 20),
            (1000, 300, 100, 20),
            (1200, 200, 100, 20),
            (1400, 400, 100, 20),
            (1600, 350, 100, 20),
            (1800, 250, 100, 20),
        ]
        
        for x, y, w, h in platforms_data:
            platform = Platform(x, y, w, h)
            self.platforms.add(platform)
            self.all_sprites.add(platform)
            
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                    self.player.jump()
                    
        # Handle continuous key presses
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player.vel_x = -PLAYER_SPEED
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player.vel_x = PLAYER_SPEED
        else:
            self.player.vel_x = 0
            
    def check_collisions(self):
        # Reset ground state
        self.player.on_ground = False
        
        # Apply gravity and check collisions
        old_y = self.player.rect.y
        
        # Check vertical movement
        self.player.rect.y += self.player.vel_y
        for platform in self.platforms:
            if self.player.rect.colliderect(platform.rect):
                if self.player.vel_y > 0:  # Falling
                    self.player.rect.bottom = platform.rect.top
                    self.player.vel_y = 0
                    self.player.on_ground = True
                elif self.player.vel_y < 0:  # Jumping up
                    self.player.rect.top = platform.rect.bottom
                    self.player.vel_y = 0
        
        # Check horizontal movement
        old_x = self.player.rect.x
        self.player.rect.x += self.player.vel_x
        for platform in self.platforms:
            if self.player.rect.colliderect(platform.rect):
                if self.player.vel_x > 0:  # Moving right
                    self.player.rect.right = platform.rect.left
                    self.player.vel_x = 0
                elif self.player.vel_x < 0:  # Moving left
                    self.player.rect.left = platform.rect.right
                    self.player.vel_x = 0
        
        # Check if player fell off the world
        if self.player.rect.top > SCREEN_HEIGHT + 200:
            self.player.rect.x = 100
            self.player.rect.y = 500
            self.player.vel_x = 0
            self.player.vel_y = 0
                    
    def update_camera(self):
        # Smooth camera that follows the player
        target_camera_x = self.player.rect.x - SCREEN_WIDTH // 2
        
        # Clamp camera to world boundaries
        world_width = SCREEN_WIDTH * 3  # Our world is 3 screens wide
        max_camera_x = world_width - SCREEN_WIDTH
        
        # Smooth camera movement
        self.camera_x = max(0, min(target_camera_x, max_camera_x))
        
    def update(self):
        self.all_sprites.update()
        self.check_collisions()
        self.update_camera()
        
    def draw(self):
        self.screen.fill(SKY_BLUE)
        
        # Draw all sprites with camera offset
        for sprite in self.all_sprites:
            draw_rect = sprite.rect.copy()
            draw_rect.x -= self.camera_x
            self.screen.blit(sprite.image, draw_rect)
            
        # Draw UI
        font = pygame.font.Font(None, 36)
        text = font.render("Use arrow keys to move, SPACE to jump", True, BLACK)
        self.screen.blit(text, (10, 10))
        
        # Draw player position
        pos_text = font.render(f"X: {self.player.rect.x}", True, BLACK)
        self.screen.blit(pos_text, (10, 50))
        
        pygame.display.flip()
        
    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
