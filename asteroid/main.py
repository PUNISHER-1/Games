import random
import pygame
from pygame import Vector2

asteroid_inages = ["asteroid/asset/asteroid1.png", "asteroid/asset/asteroid2.png", "asteroid/asset/asteroid3.png"]

def wrapiing (position, screen):
    x, y = position
    w, h = screen.get_size()
    return Vector2(x % w, y % h)


def img_centering(forward, image, position, screen):
    angle = forward.angle_to(Vector2(0, -1))
    rotated_image = pygame.transform.rotozoom(image, angle, 1.0)
    rotated_image_size = Vector2(rotated_image.get_size())
    image_pos = position - rotated_image_size // 2
    screen.blit(rotated_image, image_pos)


class Ship:
    def __init__(self, position):
        self.position = Vector2(position)
        self.image = pygame.image.load("asteroid/asset/ship.png")
        self.forward = Vector2(0, -1)
        self.bullets = []
        self.can_shoot = 0
        # self.drift = (0, 0)
        self.shoot_sound = pygame.mixer.Sound("asteroid/asset/shoot.wav")


    def update(self):
        is_key_press = pygame.key.get_pressed()  
        if is_key_press[pygame.K_UP]:
            self.position += self.forward
            # self.drift = (self.drift+ self.forward) / 2
        if is_key_press[pygame.K_DOWN]:
            self.position -= self.forward
        if is_key_press[pygame.K_LEFT]:
            self.forward = self.forward.rotate(-1)
        if is_key_press[pygame.K_RIGHT]:
            self.forward = self.forward.rotate(1)
        if is_key_press[pygame.K_SPACE] and self.can_shoot == 0:
            self.bullets.append(Bullet(Vector2(self.position), self.forward*9))
            self.shoot_sound.play()
            self.can_shoot = 60 # in millisecond
        # self.position += self.drift  # to keep ship moving in one direction afer pressing up arrow key 
        if self.can_shoot > 0:
            self.can_shoot -= clock.get_time()    
        else :
            self.can_shoot = 0     

    def draw(self,screen):
        self.position = wrapiing(self.position, screen)
        img_centering(self.forward, self.image, self.position, screen)

        # angle = self.forward.angle_to(Vector2(0, -1))
        # rotated_image = pygame.transform.rotozoom(self.image, angle, 1.0)
        # rotated_image_size = Vector2(rotated_image.get_size())
        # image_pos = self.position - rotated_image_size // 2
        # screen.blit(rotated_image, image_pos)


class Bullet:
    def __init__(self, position, velocity):
        self.position = position
        self.velocity = velocity
    
    def update(self):
        self.position += self.velocity

    def draw(self, screen):
        pygame.draw.rect(screen, (255,0,0), [self.position.x, self.position.y, 5, 5])


class Asteroid:
    def __init__(self, position, size):
        self.size = size
        self.position = Vector2(position)
        self.velocity = Vector2(random.randint(-3, 3), random.randint(-3, 3))
        self.image = pygame.image.load(asteroid_inages[size])
        self.radiis = self.image.get_width() // 2
        self.explode_sound = pygame.mixer.Sound("asteroid/asset/explode.mp3")

    def update(self):
        self.position += self.velocity 
        if self.position.x < bounce_boundary[0] or self.position.x > bounce_boundary[2]:
            self.velocity.x *= -1 
        if self.position.y < bounce_boundary[1] or self.position.y > bounce_boundary[3]:
            self.velocity.y *= -1 

    def draw(self,screen):
        screen.blit(self.image, self.position)  

    def hit(self, position):
        if self.position.distance_to(position) <= self.radiis:
            self.explode_sound.play()
            return True
        else:
            return False 

pygame.init()
screen  = pygame.display.set_mode((800,800))
bounce_boundary = [-150, -150, 950, 950]
pygame.display.set_caption("ASTEROID")
background = pygame.image.load("asteroid/asset/space.png")

game_over = False
clock = pygame.time.Clock()
ship = Ship((100,100))
# font = pygame.font.Font("any font ") #external font 
font = pygame.font.SysFont('Arial', 25,True, False)

text_loser  = font.render("YOU LOST !!", True, (255, 255, 255))
text_loser_pos  = (screen.get_width() - text_loser.get_width()) // 2, (screen.get_height() - text_loser.get_height()) // 2

text_win  = font.render("YOU WIN !!", True, (255, 255, 255))
text_win_pos  = (screen.get_width() - text_loser.get_width()) // 2, (screen.get_height() - text_loser.get_height()) // 2

asteroid_l = []
for i in range(5):
    asteroid_l.append(Asteroid((random.randint(0, screen.get_width()),random.randint(0, screen.get_height())), 0))

while not game_over:
    clock.tick(55)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True

    screen.blit(background, (0, 0))
    
    if ship is None:
        screen.blit(text_loser, text_loser_pos)
        pygame.display.update()
        continue

    if len(asteroid_l) == 0:
        screen.blit(text_win, text_win_pos)

    ship.update()
    ship.draw(screen)

    for a in asteroid_l:
        a.update()
        a.draw(screen)

        if a.hit(ship.position):
            ship = None
            break
    if ship is None:
        continue   

    deadbullets = []
    deadasteroid = []

    for b in ship.bullets:
        b.update()
        b.draw(screen)

        if b.position.x < 0 or b.position.x > screen.get_width() or b.position.y < 0 or b.position.y > screen.get_height():
            if not deadbullets.__contains__(b):
                deadbullets.append(b)

        for a in asteroid_l:
            if a.hit(b.position):
                if not deadbullets.__contains__(b):
                    deadbullets.append(b)
                if not deadasteroid.__contains__(a):
                    deadasteroid.append(a)
    
    for b in deadbullets:
        ship.bullets.remove(b)

    for a in deadasteroid:
        if a.size < 2:
            asteroid_l.append(Asteroid(a.position, a.size + 1))
            asteroid_l.append(Asteroid(a.position, a.size + 1))
        asteroid_l.remove(a)   

    pygame.display.update()
pygame.quit()
               