# Example file showing a basic pygame "game loop"
import pygame
import math
import random
# pygame setup

class Bullet(pygame.sprite.Sprite):
    def __init__(self, start_pos, target_pos, speed):
        super().__init__()
        self.image = pygame.Surface((20,5))
        self.image.fill((255, 255, 0)) # Yellow bullet
        self.rect = self.image.get_rect(center=start_pos)
        self.speed = 5
        speed= self.speed

        # Calculate direction vector
        dx = target_pos[0] - start_pos[0]
        dy = target_pos[1] - start_pos[1]
        dist = math.hypot(dx, dy)

        if dist > 0:
            self.vel_x = (dx / dist) * speed
            self.vel_y = (dy / dist) * speed
        else:
            self.vel_x = 0
            self.vel_y = 0

    def update(self):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

        # Remove if off-screen (example for a 800x600 screen)
        if not pygame.Rect(0, 0, 1280, 720).colliderect(self.rect):
            self.kill() # Removes sprite from all groups


pygame.init()
bullets = pygame.sprite.Group()
enemies=pygame.sprite.Group()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            start_pos = pygame.mouse.get_pos() # Example: center of screen
            target_pos = (100, 100) # Example: mouse position
            bullet = Bullet(start_pos, target_pos, speed=20)
            bullets.add(bullet)



    # fill the screen with a color to wipe away anything from last frame
    screen.fill("purple")

    # RENDER YOUR GAME HERE
    

    # flip() the display to put your work on screen
    bullets.update()         # Update all bullets
    bullets.draw(screen)     # Draw all bullets
    enemies.update()
    enemies.draw(screen)
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()