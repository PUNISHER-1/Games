import random
import pygame
from pygame.locals import*

# xxx_rect[1] is y 

pygame.init()  #initialize pygame
screen = pygame.display.set_mode((1800,800)) #to set display
pygame.display.set_caption("BREAKING BRICK") #screen title 

paddle = pygame.image.load("Brick breaker/asset/paddle.png")
paddle = paddle.convert_alpha() # align image pixel format to screen format help in rendering 
paddle_rect = paddle.get_rect() # convert paddle in rect to pos it using corner 
paddle_rect[0] = (screen.get_width() - paddle.get_width()) // 2 # cord of x for placing it at center 
paddle_rect[1] = screen.get_height() - 40 # to place paddel 10px above botoom of screen 
  
football = pygame.image.load("Brick breaker/asset/football.png")
football = football.convert_alpha()
football_rect = football.get_rect()
football_rect.topleft = (300,300) # topleft (corner kind) property of rect to change cord to 300 300
football_sx, football_sy = (3.0, 3.0) # initial spd 
football_served = False # stop ball from falling down as code run   

brick = pygame.image.load("Brick breaker/asset/brick.png")
brick = brick.convert_alpha()
brick_rect = brick.get_rect()

bricks = []
brick_rows = 3
brick_gap = random.randint(3,16)
brick_col = screen.get_width() // (brick_rect[2] + brick_gap)
side_gap = (screen.get_width() - (brick_rect[2] + brick_gap)*brick_col +brick_gap ) // 2


for i in range(brick_rows):
    brickY = i * (brick_rect[3] + brick_gap)
    for j in range(brick_col):
        brickX  = j * (brick_rect[2] + brick_gap) +side_gap
        bricks.append((brickX,brickY))

  
clock = pygame.time.Clock()
game_over = False # for game loop 

paddle_x = paddle_rect[0] #initialize paddle x at center 

while not game_over:  #main game loop to keep runn screen
    dt = clock.tick(50) # for fps
    screen.fill((0,0,0)) #blk color for screen

    for i in bricks:
        screen.blit(brick, i)

    screen.blit(paddle, paddle_rect)

    pressed = pygame.key.get_pressed()
    if pressed[K_LEFT]:
        paddle_x -= 0.5 * dt 
    if pressed[K_RIGHT]:
        paddle_x += 0.5 * dt 
    paddle_rect[0] = paddle_x  

    screen.blit(football, football_rect) 

    if pressed[K_SPACE]:
        football_served = True

    if football_served:    
        football_rect[0] += football_sx 
        football_rect[1] += football_sy 

#  ball touching and bouncing back paddle

    if paddle_rect[0] + paddle_rect.width >= football_rect[0] >= paddle_rect[0] and football_rect[1] + football_rect.height >= paddle_rect[1] and football_sy > 0 :
        football_sy *= -1
        football_sx *= 1.01
        football_sy *= 1.01 # inc spd 
        continue

# deleting brick
    deleted_brick = None
    for i in bricks:
        bx, by = i
        if bx <= football_rect[0] <= bx + brick_rect.width and by <= football_rect[1] <= by + brick_rect.height:
            deleted_brick = i

            if football_rect[0] <= bx + 2 or football_rect[0] >= bx + brick_rect.width - 2:
                football_sx *= -1
            if football_rect[1] <= by + 2 or football_rect[1] >= by + brick_rect.height - 2:
                football_sy *= -1
            
 
    if deleted_brick is not None:
        bricks.remove(deleted_brick)

#  top hit 
    if football_rect[1] <= 0:
        football_rect[1] = 0
        football_sy *= -1
# bottom hit
    if football_rect[1] >= screen.get_height() - football_rect.height:
        football_served = False
        football_rect.topleft = (300,300)
        football_sx, football_sy = (3.0, 3.0)
         
# left hit
    if football_rect[0] <= 0:
        football_rect[0] = 0
        football_sx *= -1
# rihjt hit
    if football_rect[0] >= screen.get_width() - football_rect.width:
        football_rect[0] = screen.get_width() - football_rect.width
        football_sx *= -1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True


    pygame.display.update()
pygame.quit()