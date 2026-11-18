import pygame
import sys
import random

pygame.init()

window_width = 800
window_height = 600
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Week 5: Classes - Start")

clock = pygame.time.Clock()

# -----------------------------
# Classes
# -----------------------------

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

        # Keep rect synced with coordinates
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, surface):
        pygame.draw.rect(surface, (50, 200, 50), self.rect)


class Enemy:
    def __init__(self):
        # Spawn position and velocity are provided
        self.x = random.choice([-50, window_width + 50])
        self.y = random.randint(-50, window_height + 50)
        
        self.vx = random.randint(-2, 2)
        self.vy = random.randint(-2, 2)
        
        # TODO: Check if self.vx AND self.vy are exactly 0. 
        # If they are, set self.vx to 2 so the enemy doesn't stand still.
        
            
        self.size = 25
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    def update(self):
        # TODO: Add self.vx to self.x, and self.vy to self.y
        
        # TODO: Update self.rect.x and self.rect.y with the new self.x and self.y
        pass

    def draw(self, surface):
        pygame.draw.rect(surface, (200, 50, 50), self.rect)

# -----------------------------
# Main Loop
# -----------------------------

# TODO: Create a player object called 'player'


# TODO: Create an empty list called 'enemies'
# TODO: Use a for loop to add 10 Enemy() objects to the list | enemies.append(...)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    # TODO: Call the move() method of the player and pass 'keys'


    # TODO: Loop through all enemies in the list
    
        # TODO: Inside the loop, call the update() method of the enemy
        
        # TODO: Inside the loop, check for collision. The exit logic is already prepared.
        # if ... :
        #    print("Game Over!")
        #    pygame.quit()
        #    sys.exit()


    screen.fill((30, 30, 30))
    
    # TODO: Call the draw() method of the player
    
    
    # TODO: Loop through all enemies and call their draw() method
    

    pygame.display.flip()
    clock.tick(60)