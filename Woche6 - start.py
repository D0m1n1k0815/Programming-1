import pygame
import sys
import random
import math  # NEW: Needed to calculate the direction toward the player

pygame.init()

window_width = 800
window_height = 600
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Week 6: Inheritance")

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


# TODO 1: Transform Enemy into a basic Parent Class (set vx and vy to 0)
# CHALLENGE 1: Add self.color = (200, 50, 50) and use it in draw()
class Enemy:
    def __init__(self):
        self.x = random.choice([-50, window_width + 50])
        self.y = random.randint(-50, window_height + 50)
        
        self.vx = random.randint(-2, 2)
        self.vy = random.randint(-2, 2)
        
        if self.vx == 0 and self.vy == 0:
            self.vx = 2
            
        self.size = 25
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, surface):
        pygame.draw.rect(surface, (200, 50, 50), self.rect)


# TODO 2: Create RandomEnemy(Enemy) with random vx and vy
# CHALLENGE 3: Make sure vx and vy are not both 0
class RandomEnemy(Enemy):
    def __init__(self):
        pass


# TODO 3: Create ChaserEnemy(Enemy) that aims at target_player
# CHALLENGE 1 & 2: Give it a custom color and a random speed
class ChaserEnemy(Enemy):
    def __init__(self, target_player):
        pass


player = Player()

# TODO 4: Fill the enemies list with both RandomEnemy and ChaserEnemy
enemies = []
for i in range(10):
    enemies.append(Enemy())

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
            
        # TODO 5: Handle respawning for both enemy types (hint: use isinstance)
        if enemy.x > window_width + 51 or enemy.x < -51 or enemy.y > window_height + 51 or enemy.y < -51:
            enemy.__init__()

    screen.fill((30, 30, 30))
    
    player.draw(screen)
    
    for enemy in enemies:
        enemy.draw(screen)

    pygame.display.flip()
    clock.tick(60)