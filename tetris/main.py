import random
import pygame

pygame.init()
screen = pygame.display.set_mode((400,500))
pygame.display.set_caption("TETRIS")

blocks = [ # for shapes wrt 3x3 matrix starting from 0
    [[1,4,7], [3,4,5]], #straight
    [[1,3,4,5,7]], #crosss
    [[0,1,4,5], [1,3,4,6]], #2 0n 2
    [[1,2,3,4], [0,3,4,7]],
    [[0,1,3,6], [0,1,2,5], [2,5,7,8], [3,6,7,8]], # l shap
    [[1,2,5,8], [5,6,7,8], [0,3,6,7], [0,1,2,3]], #l shape 2
    [[0,3,4,6], [4,6,7,8], [2,4,5,8], [0,1,2,4]], #t shaped
    [[0,1,3,4]]
]

colors = [
    (122,78,0), 
    (0, 230, 200),
    (100,45,69),
    (40,230,50),
    (255,0,0),
    (0,0,255),
    (199, 77, 81),
    (114, 151, 125),
    (154, 193, 17),
    (16, 58, 238),
    (124, 215, 64),
]

grid_size = 20
cols = screen.get_width() // grid_size
rows = screen.get_height() // grid_size
x_gap= (screen.get_width() - cols * grid_size)
y_gap=(screen.get_height() - rows * grid_size)


class Block:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.type = random.randint(0, len(blocks) - 1)
        self.rotation = 0
        self.color = colors[random.randint(0, len(colors) - 1)]

    def shape(self):
        return blocks[self.type][self.rotation]   


def draw_grid(row, col, x_gap, y_gap, grid_size):
    for y in range(row):
        for x in range(col):
            pygame.draw.rect(screen, (100, 100, 100), [x*grid_size + x_gap, y*grid_size + y_gap, grid_size, grid_size], 1)
            if game_board[x][y] != (0,0,0):
                pygame.draw.rect(screen, game_board[x][y], [x*grid_size + x_gap + 1, y*grid_size + y_gap + 1, grid_size -1, grid_size -1])


def draw_block():
    for y in range(3):
        for x in range(3):
           if y*3 + x in block.shape():
               pygame.draw.rect(screen, block.color, [(x + block.x) * grid_size + x_gap + 1, (y + block.y) * grid_size + y_gap + 1, grid_size - 2, grid_size - 2 ])


def rotate():
    last_rotation = block.rotation # keep track of rotation 
    block.rotation = (block.rotation + 1) % len(blocks[block.type])
    can_rotate = True
    for y in range(3):
        for x in range(3):
            if y * 3 + x  in block.shape():
                if collide(0,0): #block.y + y >= rows -1 or block.x + x < 1 or block.x + x >= cols -1 or block.y + y < 0 :
                    can_rotate = False
    if not can_rotate:
        block.rotation = last_rotation


def collide(nx, ny):
    collide = False
    for y in range(3):
        for x in range(3):
            if y * 3 + x in block.shape():
                if ny + y + block.y < 0 or block.y + y + ny > rows -1 :
                    collide = True
                    break
                if nx + x + block.x < 0 or block.x + x + nx > cols -1 :
                    collide = True
                    break
                if game_board[nx + x + block.x][ny + y + block.y] != (0,0,0):
                    collide = True
                    break
    return collide            


def drop_block():
    drop =  True
    for y in range(3):
        for x in range(3):
            if y * 3 + x  in block.shape():
                if collide(0,1) :
                    drop = False
    if drop :                
        block.y += 1
    else:
        for y in range(3):    
            for x in range(3):
                if y * 3 + x in block.shape():
                    game_board[x + block.x][y + block.y] = block.color
    return drop                 


def side_move(mx):
    side =  True
    for y in range(3):
        for x in range(3):
            if y * 3 + x  in block.shape():
                if collide(mx, 0):#block.x + x >= cols -1 and mx == 1:
                    side = False
                # elif block.x + x < 1 and mx == -1 :
                #     side = False    
    if side :                
        block.x += mx
    else:
        drop_block()    


def find_line():
    line = 0 
    for y in range(rows):
        empty = 0 
        for x in range(cols):
            if game_board[x][y] == (0,0,0):
                empty +=1
        if empty == 0:
            line += 1   
            for y2 in range(y,1,-1):
                for x2 in range(cols):
                    game_board[x2][y2] = game_board [x2][y2-1]
    return line


block = Block((cols - 1) // 2, 0) # coordinates fro block drawing 
clock  = pygame.time.Clock()
fps = 10
game_over = False
score = 0
font = pygame.font.SysFont('Arial', 25,True, False )
game_font = pygame.font.SysFont('Arial', 50,True, False )
game_ovrtext = game_font.render("GAME OVER", True, (255,255,255))
game_finish = False

game_board = []
for i in range(cols):
    new_col = []
    for j in range(rows):
        new_col.append((0,0,0))
    game_board.append(new_col)


while not game_over:
    clock.tick(fps)
    screen.fill((0,0,0))

    draw_grid(col= cols, row= rows ,x_gap= x_gap, y_gap= y_gap, grid_size= grid_size )
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
            continue

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_LEFT:
            side_move(-1)        
        if event.key == pygame.K_RIGHT:
            side_move(1)        
        if event.key == pygame.K_UP:
            rotate()        

    if block is not None:
        draw_block()
        if event.type != pygame.KEYDOWN:        
            if not drop_block() and not game_finish:
                score += find_line()
                block = Block(random.randint(4, cols-4),0) 
                if collide(0,0):
                    game_finish = True 
    
    text = font.render("SCORE:" + str(score), True, (255,255,255))
    screen.blit(text, [0,0])

    if game_finish == True:
        screen.blit(game_ovrtext, [(screen.get_width() - game_ovrtext.get_width()) // 2, (screen.get_height() - game_ovrtext.get_height()) //2 ])

    pygame.display.update()        
pygame.quit()    
