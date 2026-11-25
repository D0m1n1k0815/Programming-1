import pygame
import sys
import random
import math  # NEW: Needed to calculate the direction toward the player

pygame.init()

window_width = 800
window_height = 600
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Week 6: Inheritance - Final")

clock = pygame.time.Clock()


class Player:
    def __init__(self):
        self.x = 400
        self.y = 300
        self.size = 20
        self.speed = 5
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
        if keys[pygame.K_UP]:
            self.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.y += self.speed

        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, surface):
        pygame.draw.rect(surface, (50, 200, 50), self.rect)


# CHANGED: The original Enemy class is now the parent class (base class).
# It contains everything that ALL enemies have in common.
class Enemy:
    def __init__(self):
        self.x = random.choice([-50, window_width + 50])
        self.y = random.randint(-50, window_height + 50)
        
        # Default values for velocity and color (overridden by subclasses)
        self.vx = 0
        self.vy = 0
        self.color = (200, 50, 50)
            
        self.size = 25
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, surface):
        # CHANGED: Uses self.color instead of a hardcoded RGB value
        pygame.draw.rect(surface, self.color, self.rect)


# NEW: Subclass 1 - Moves randomly (the original behavior)
class RandomEnemy(Enemy):
    def __init__(self):
        # Calls the parent's __init__ (sets position, size, rect, default color)
        super().__init__()
        
        # Custom logic for random velocity
        self.vx = random.randint(-2, 2)
        self.vy = random.randint(-2, 2)
        
        if self.vx == 0 and self.vy == 0:
            self.vx = 2


# NEW: Subclass 2 - Aims at the player's current position when spawning
class ChaserEnemy(Enemy):
    # Receives the player object to read its current coordinates
    def __init__(self, target_player):
        super().__init__()
        self.color = (255, 165, 0)         # Orange, to visually distinguish it from RandomEnemy
        self.speed = random.randint(2, 6)  # Random speed for each spawn
        
        # Calculate distance vector between enemy and player
        dx = target_player.x - self.x
        dy = target_player.y - self.y
        
        # Calculate direct distance (hypotenuse) using the Pythagorean theorem
        distance = math.hypot(dx, dy)
        
        # Normalize the direction vector (length 1) and multiply by speed
        if distance > 0:
            self.vx = (dx / distance) * self.speed
            self.vy = (dy / distance) * self.speed


player = Player()

enemies = []
# CHANGED: Spawn a mix of both enemy types (5 random, 5 chasers = 10 total)
for i in range(5):
    enemies.append(RandomEnemy())
    enemies.append(ChaserEnemy(player))  # Must pass 'player' here!

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    player.move(keys)

    for enemy in enemies:
        enemy.update()
        
        if player.rect.colliderect(enemy.rect):
            print("Game Over!")
            pygame.quit()
            sys.exit()
            
        # Respawn enemy when it leaves the screen bounds
        if enemy.x > window_width + 51 or enemy.x < -51 or enemy.y > window_height + 51 or enemy.y < -51:
            # CHANGED: Since ChaserEnemy requires 'player', check the enemy's class type
            if isinstance(enemy, ChaserEnemy):
                enemy.__init__(player)
            else:
                enemy.__init__()

    screen.fill((30, 30, 30))
    
    player.draw(screen)
    
    for enemy in enemies:
        enemy.draw(screen)

    pygame.display.flip()
    clock.tick(60)