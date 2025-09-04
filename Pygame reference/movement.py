import pygame 
pygame.init()
class player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((100, 100))
        self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect()
        self.rect.center = (600, 680)
        self.y_velocity = 0
        self.gravity = 1
        self.on_ground = True

    def move(self):
        keys = pygame.key.get_pressed()
        self.punch()
        # Horizontal movement
        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
            self.resspawn()
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
            self.resspawn()
        # Jump
        if keys[pygame.K_UP] and self.on_ground:
            self.jump()
        # Gravity
        self.rect.y += self.y_velocity
        if not self.on_ground:
            self.y_velocity += self.gravity
        # Ground collision
        if self.rect.bottom >= 720:
            self.rect.bottom = 720
            self.y_velocity = 0
            self.on_ground = True
        else:
            self.on_ground = False

    def jump(self):
        self.y_velocity = -30
        self.on_ground = False
    def resspawn(self):
        if self.rect.x <0:
            self.rect.x = 1200
        if self.rect.x >1201:
            self.rect.x =1
    def punch(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            old_center = self.rect.center
            self.image = pygame.Surface((200, 50))
            self.image.fill((255, 0, 0))
            self.rect = self.image.get_rect()
            self.rect.center = old_center
        else:
            old_center = self.rect.center
            self.image = pygame.Surface((100, 100))
            self.image.fill((0, 255, 0))
            self.rect = self.image.get_rect()
            self.rect.center = old_center

screen = pygame.display.set_mode((1200,720))
pygame.display.set_caption("Hello World")
font = pygame.font.Font(None, 36)
text = font.render("Hello, World!", True, (255, 255, 255))
text_rect = text.get_rect(center=(600, 30))
running = True
player1 = player()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    player1.move()
    screen.blit(player1.image, player1.rect)
    screen.blit(text, text_rect)
    clock = pygame.time.Clock()
    clock.tick(60)
    pygame.display.flip()

pygame.quit()